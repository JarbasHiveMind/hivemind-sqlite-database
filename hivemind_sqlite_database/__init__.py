import copy
import json
import os.path
import sqlite3
import threading
import time
from contextlib import contextmanager
from typing import ClassVar, Iterable, Iterator, List, Optional, Union

from ovos_utils.log import LOG
from ovos_utils.xdg_utils import xdg_data_home

from hivemind_plugin_manager.database import AbstractDB, Client, KeyInUseError

from dataclasses import dataclass

# sqlcipher3 has its own exception classes, not subclasses of sqlite3.Error
_DB_ERRORS = (sqlite3.Error,)
try:
    import sqlcipher3
    _DB_ERRORS += (sqlcipher3.Error,)
except ImportError:
    pass

_VALID_COLUMNS = frozenset({
    "client_id", "api_key", "name", "description", "is_admin",
    "last_seen", "intent_blacklist", "skill_blacklist", "message_blacklist",
    "allowed_types", "password",
    "can_broadcast", "can_escalate", "can_propagate", "metadata",
})


@dataclass
class SQLiteDB(AbstractDB):
    """Database implementation using SQLite."""
    name: str = "clients"
    subfolder: str = "hivemind-core"
    password: Optional[str] = None
    # Overrides the computed xdg path entirely, e.g. ":memory:" for tests.
    # Every thread's connection is opened against this same target, so
    # nothing ever silently falls back to the real client database.
    # ":memory:" becomes a named shared in-memory database, one per
    # SQLiteDB instance, so worker threads see the same tables as the
    # thread that created them.
    db_path: Optional[str] = None

    atomic_writes: ClassVar[bool] = True

    # How long SQLite waits for a file lock held by another connection
    # before giving up with SQLITE_BUSY, in milliseconds.
    BUSY_TIMEOUT_MS: ClassVar[int] = 10000

    def __post_init__(self):
        """
        Initialize the SQLiteDB connection.

        When *password* is set the database is opened via ``sqlcipher3`` and
        encrypted with AES-256 (SQLCipher).  The system library
        ``libsqlcipher0`` must be installed and ``sqlcipher3`` must be
        available (``pip install hivemind-sqlite-database[cipher]``).

        When *password* is ``None`` (default) the standard ``sqlite3`` module
        is used and the database file is unencrypted.

        Each thread gets its own connection (see :attr:`conn`). A single
        shared connection is not usable from several threads at once: the
        transaction state belongs to the connection, so one thread's
        ``COMMIT`` ends another thread's transaction and resets its
        in-flight statements. Under a threaded network backend that shows
        up as ``sqlite3.ProgrammingError: bad parameter or other API
        misuse`` and as writes that land with corrupted bindings.
        """
        if self.db_path is not None:
            self._db_path = self.db_path
            if self._db_path == ":memory:":
                # A plain ":memory:" database belongs to the one connection
                # that opened it, so the next thread would open a second,
                # empty database and find no tables. Give it a name and a
                # shared cache instead. The name carries the instance id, so
                # two in-memory databases in one process stay independent.
                self._db_path = f"file:hivemind-{id(self):x}?mode=memory&cache=shared"
        else:
            self._db_path = os.path.join(xdg_data_home(), self.subfolder, self.name + ".db")
        self._is_uri = self._db_path.startswith("file:")
        parent = os.path.dirname(self._db_path)
        if parent and not self._is_uri:
            os.makedirs(parent, exist_ok=True)
        LOG.debug(f"sqlite database path: {self._db_path}")

        if self.password is not None and self.password == "":
            raise ValueError("password must be non-empty when encryption is enabled")

        self._write_lock = threading.Lock()
        try:
            self._set_wal_mode()
            if "mode=memory" in self._db_path:
                # A shared in-memory database lives only while a connection to
                # it is open. Hold one for the lifetime of this object so the
                # tables survive a thread closing its own connection.
                self._keepalive = self._connect()
            self._initialize_database()
            self._maybe_migrate()
        except _DB_ERRORS as e:
            LOG.error(f"Failed to open {self._db_path}: {e}. Check the "
                      f"password, the file and its permissions.")
            raise

    def _set_wal_mode(self) -> None:
        """Set WAL mode, and wait while another process makes the file.

        SQLite does not use the busy timeout for this change: when another
        connection is about to write, it reports a locked database at once.
        """
        deadline = time.monotonic() + self.BUSY_TIMEOUT_MS / 1000
        while True:
            try:
                self.conn.execute("PRAGMA journal_mode=WAL")
                return
            except _DB_ERRORS as e:
                if "locked" not in str(e) or time.monotonic() >= deadline:
                    raise
            time.sleep(0.02)

    def _connect(self):
        """Open one new connection to the backing file."""
        if self.password is not None:
            try:
                import sqlcipher3 as _sqlcipher
            except ImportError:
                raise ImportError(
                    "sqlcipher3 is required to open an encrypted SQLite database. "
                    "Install the system library (e.g. 'apt install libsqlcipher-dev') "
                    "then: pip install hivemind-sqlite-database[cipher]"
                )
            conn = _sqlcipher.connect(self._db_path, check_same_thread=False,
                                      uri=self._is_uri)
            conn.row_factory = _sqlcipher.Row
            escaped_password = self.password.replace("'", "''")
            conn.execute(f"PRAGMA key='{escaped_password}'")
        else:
            conn = sqlite3.connect(self._db_path, check_same_thread=False,
                                   uri=self._is_uri)
            conn.row_factory = sqlite3.Row
        conn.execute(f"PRAGMA busy_timeout={int(self.BUSY_TIMEOUT_MS)}")
        return conn

    @property
    def conn(self):
        """The calling thread's own connection, opened on first use.

        Connections are cheap and WAL lets many readers run beside one
        writer, so a per-thread connection costs a file handle and buys
        real thread safety. ``_write_lock`` still serialises writers
        in-process so they do not fight over the file lock.
        """
        local = self._thread_state()
        conn = getattr(local, "conn", None)
        if conn is None:
            conn = local.conn = self._connect()
        return conn

    @conn.setter
    def conn(self, value) -> None:
        """Adopt an already-open connection for the calling thread only.

        Any other thread that later touches ``.conn`` still opens its own
        connection against ``self._db_path`` — if that is the real client
        database, that thread silently writes to it. Pass ``db_path``
        (e.g. ``":memory:"``) to the constructor instead so every thread,
        present and future, agrees on the same target; this setter exists
        only for single-threaded call sites that already hold a connection
        they want reused.
        """
        self._thread_state().conn = value

    def _thread_state(self) -> threading.local:
        local = self.__dict__.get("_local")
        if local is None:
            local = self.__dict__["_local"] = threading.local()
        return local

    def close(self) -> None:
        """Close the calling thread's connection, if it has one."""
        local = self._thread_state()
        conn = getattr(local, "conn", None)
        if conn is not None:
            local.conn = None
            try:
                conn.close()
            except _DB_ERRORS as e:
                LOG.error(f"Failed to close {self._db_path}: {e}")

    def _initialize_database(self):
        """Initialize the database schema."""
        with self.conn:
            # crypto key is always 16 chars
            # name description and api_key shouldnt be allowed to go over 255
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    client_id INTEGER PRIMARY KEY,
                    api_key VARCHAR(255) NOT NULL,
                    name VARCHAR(255),
                    description VARCHAR(255),
                    is_admin BOOLEAN DEFAULT FALSE,
                    last_seen REAL DEFAULT -1,
                    intent_blacklist TEXT,
                    skill_blacklist TEXT,
                    message_blacklist TEXT,
                    allowed_types TEXT,
                    password TEXT,
                    can_broadcast BOOLEAN DEFAULT TRUE,
                    can_escalate BOOLEAN DEFAULT TRUE,
                    can_propagate BOOLEAN DEFAULT TRUE,
                    metadata TEXT
                )
            """)
            # api_key is looked up on every client connection admission
            # (get_client_by_api_key), so a full table scan there is hot.
            self.conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_clients_api_key ON clients(api_key)"
            )
            columns = {
                row["name"]
                for row in self.conn.execute("PRAGMA table_info(clients)").fetchall()
            }
            if "metadata" not in columns:
                self.conn.execute("ALTER TABLE clients ADD COLUMN metadata TEXT")

    def _maybe_migrate(self) -> None:
        """Run schema migration if the on-disk version is behind ``SCHEMA_VERSION``.

        Persisted version lives in SQLite's ``PRAGMA user_version`` (a
        signed integer slot reserved exactly for this use case).
        Tolerates older HPM versions that predate ``SCHEMA_VERSION``.
        """
        target = getattr(AbstractDB, "SCHEMA_VERSION", 1)
        stored = self.conn.execute("PRAGMA user_version").fetchone()[0]
        # Tolerate older HPM that predates the forward-compat guard, the
        # same way SCHEMA_VERSION is read defensively above.
        if hasattr(self, "_check_forward_compat"):
            self._check_forward_compat(int(stored))
        if stored < target:
            LOG.info("SQLiteDB: migrating schema v%d -> v%d", stored, target)
            # Migrate row rewrites and the user_version bump share one
            # transaction so a crash never leaves the DB at "migrated rows
            # but stale sentinel" or vice versa.
            with self._write_lock, self.conn:
                self._migrate_locked(from_version=stored)
                self.conn.execute(f"PRAGMA user_version = {int(target)}")

    def migrate(self, from_version: int) -> None:
        """Migrate on-disk rows to the current ``SCHEMA_VERSION``.

        Idempotent and crash-safe: a partial migration re-run produces the
        same final state because the merge is ``setdefault``-style (never
        clobbers explicit metadata values) and the legacy columns are
        unconditionally NULLed in the same transaction.

        v1 -> v2: fold ``intent_blacklist`` / ``skill_blacklist`` column
        values into each row's ``metadata`` JSON dict, then NULL the
        legacy columns. ``message_blacklist`` is purged outright (the
        field is not part of the ``Client`` data model). The columns
        themselves remain in the table (SQLite ``ALTER TABLE ... DROP
        COLUMN`` is unreliable on older versions) but are no longer
        written by ``add_item``.
        """
        if from_version >= 2:
            return
        with self._write_lock, self.conn:
            self._migrate_locked(from_version=from_version)

    def _migrate_locked(self, from_version: int) -> None:
        """Inner migration body — assumes the caller already holds
        ``_write_lock`` and is inside a ``with self.conn`` transaction.
        Lets ``_maybe_migrate`` bundle the version-sentinel bump into the
        same transaction as the row rewrites."""
        if from_version >= 2:
            return
        for row in self.conn.execute(
            "SELECT client_id, intent_blacklist, skill_blacklist, "
            "message_blacklist, metadata FROM clients"
        ).fetchall():
            metadata = self._metadata_from_row(row) or {}
            # Drop any pre-existing metadata["message_blacklist"]
            # from earlier migration runs that folded it in.
            metadata.pop("message_blacklist", None)
            for key in ("intent_blacklist", "skill_blacklist"):
                raw = row[key]
                if not raw:
                    continue
                try:
                    legacy = json.loads(raw)
                except (TypeError, ValueError):
                    continue
                if legacy and key not in metadata:
                    metadata[key] = list(legacy)
            self.conn.execute(
                "UPDATE clients SET intent_blacklist = NULL, "
                "skill_blacklist = NULL, message_blacklist = NULL, "
                "metadata = ? WHERE client_id = ?",
                (self._metadata_to_json(metadata), int(row["client_id"])),
            )

    def add_item(self, client: Client) -> bool:
        """
        Add a client to the SQLite database.

        Args:
            client: The client to be added.

        Returns:
            True if the addition was successful, False otherwise.
        """
        try:
            with self._write_lock, self.conn:
                self._write_row(client)
            return True
        except _DB_ERRORS as e:
            LOG.error(f"Failed to add client to {self._db_path}: {e}")
            return False

    def _write_row(self, client: Client) -> None:
        """Store ``client``, in the transaction of the caller."""
        self.conn.execute("""
            INSERT OR REPLACE INTO clients (
                client_id, api_key, name, description, is_admin,
                last_seen, intent_blacklist, skill_blacklist,
                message_blacklist, allowed_types, password,
                can_broadcast, can_escalate, can_propagate, metadata
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            client.client_id, client.api_key, client.name, client.description,
            client.is_admin, client.last_seen,
            # Legacy OVOS blacklist columns are no longer written —
            # the data lives in ``Client.metadata`` (see SCHEMA_VERSION
            # v2 migration). Columns kept in the table for back-compat
            # with older readers; NULLed on write so the disk stays
            # clean.
            None,
            None,
            None,
            json.dumps(client.allowed_types),
            client.password,
            client.can_broadcast, client.can_escalate, client.can_propagate,
            self._metadata_to_json(client.metadata or {}),
        ))

    @contextmanager
    def _exclusive(self) -> Iterator[None]:
        """A transaction that no other writer can enter, from its first read.

        A plain transaction takes the write lock of SQLite at its first
        write, so another process could write between a read and that write.
        """
        with self._write_lock:
            self.conn.execute("BEGIN IMMEDIATE")
            with self.conn:  # commits, or rolls back on an error
                yield

    def _is_key_in_use(self, api_key: str) -> bool:
        return self.conn.execute("SELECT 1 FROM clients WHERE api_key = ?",
                                 (api_key,)).fetchone() is not None

    def insert_item(self, client: Client) -> int:
        if client.api_key == "revoked":
            raise ValueError("'revoked' is not an access key, it marks a revoked client")
        with self._exclusive():
            if self._is_key_in_use(client.api_key):
                raise KeyInUseError(f"client '{client.name}' was not added: "
                                    f"another client holds its access key")
            client = copy.copy(client)
            client.client_id = self.conn.execute(
                "SELECT COALESCE(MAX(client_id), 0) + 1 FROM clients").fetchone()[0]
            self._write_row(client)
        return client.client_id

    def replace_item_if_unchanged(self, old: Client, new: Client) -> bool:
        if old.client_id != new.client_id:
            raise ValueError("old and new must have the same client_id")
        with self._exclusive():
            row = self.get_client_by_id(old.client_id)
            if row is None or not row.same_row(old):
                return False
            if new.api_key not in (row.api_key, "revoked") and \
                    self._is_key_in_use(new.api_key):
                raise KeyInUseError(f"client {new.client_id} was not changed: "
                                    f"another client holds its new access key")
            new = copy.copy(new)
            new.last_seen = row.last_seen
            self._write_row(new)
        return True

    def touch_item(self, client_id: int, api_key: str, last_seen: float) -> bool:
        with self._write_lock, self.conn:
            return self.conn.execute(
                "UPDATE clients SET last_seen = ? WHERE client_id = ? AND api_key = ?",
                (last_seen, client_id, api_key)).rowcount == 1

    def search_by_value(self, key: str, val: Union[str, bool, int, float]) -> List[Client]:
        """
        Search for clients by a specific key-value pair in the SQLite database.

        Args:
            key: The key to search by.
            val: The value to search for.

        Returns:
            A list of clients that match the search criteria.

        Raises:
            sqlite3.Error: the read failed (``sqlcipher3.Error`` for an
                encrypted database). An empty list would tell hivemind-core
                that the client does not exist or has no pinned key.
        """
        if key not in _VALID_COLUMNS:
            LOG.error(f"Invalid search key: {key!r}")
            return []
        try:
            # deliberately NOT wrapped in ``with self.conn`` — that context
            # manager commits the connection's transaction on exit, which a
            # read has no business doing.
            cur = self.conn.execute(f"SELECT * FROM clients WHERE {key} = ?", (val,))
            rows = cur.fetchall()
            return [self._row_to_client(row) for row in rows]
        except _DB_ERRORS as e:
            LOG.error(f"Failed to search clients in {self._db_path}: {e}")
            raise

    def get_client_by_id(self, client_id: int) -> Optional[Client]:
        """Fetch a single client row by primary key.

        Targeted lookup used by :meth:`refresh` on the admission hot
        path — avoids the full ``search_by_value`` fallback. Returns
        ``None`` if the row does not exist. Raises like
        :meth:`search_by_value` when the read fails.
        """
        if client_id is None:
            return None
        try:
            cur = self.conn.execute(
                "SELECT * FROM clients WHERE client_id = ?", (int(client_id),),
            )
            row = cur.fetchone()
            if row is None:
                return None
            return self._row_to_client(row)
        except _DB_ERRORS as e:
            LOG.error(f"Failed to fetch client {client_id} from {self._db_path}: {e}")
            raise
        except (TypeError, ValueError) as e:
            LOG.error(f"Failed to fetch client {client_id} from {self._db_path}: {e}")
            return None

    def __len__(self) -> int:
        """Get the number of clients in the database.

        Raises when the read fails: hivemind-core takes the next
        ``client_id`` from this number, and ``0`` would replace a client.
        """
        try:
            cur = self.conn.execute("SELECT COUNT(*) FROM clients")
            return cur.fetchone()[0]
        except _DB_ERRORS as e:
            LOG.error(f"Failed to count clients in {self._db_path}: {e}")
            raise

    def __iter__(self) -> Iterable['Client']:
        """
        Iterate over all clients in the SQLite database.

        Returns:
            An iterator over the clients in the database.
        """
        try:
            for row in self.conn.execute("SELECT * FROM clients"):
                yield self._row_to_client(row)
        except _DB_ERRORS as e:
            LOG.error(f"Failed to list clients in {self._db_path}: {e}")
            raise

    def commit(self) -> bool:
        """Commit changes to the SQLite database."""
        try:
            with self._write_lock:
                self.conn.commit()
            return True
        except _DB_ERRORS as e:
            LOG.error(f"Failed to commit {self._db_path}: {e}")
            return False

    @staticmethod
    def _row_to_client(row: sqlite3.Row) -> Client:
        """Convert a database row to a Client instance.

        Legacy OVOS blacklist columns are no longer passed as kwargs to
        ``Client(...)`` — after the v2 migration they are NULL on disk
        and the canonical data lives in ``metadata``. If a row predates
        migration (e.g. read by an older plugin version that didn't
        migrate, then read again here), the values are folded into
        ``metadata`` locally as a defensive fallback.
        """
        metadata = SQLiteDB._metadata_from_row(row) or {}
        # message_blacklist was removed from the Client data model — drop
        # any residual metadata key from earlier migrations.
        metadata.pop("message_blacklist", None)
        for key in ("intent_blacklist", "skill_blacklist"):
            raw = row[key] if key in row.keys() else None
            if not raw or key in metadata:
                continue
            try:
                legacy = json.loads(raw)
            except (TypeError, ValueError):
                continue
            if legacy:
                metadata[key] = list(legacy)
        return Client(
            client_id=int(row["client_id"]),
            api_key=row["api_key"],
            name=row["name"],
            description=row["description"],
            is_admin=bool(row["is_admin"]),
            last_seen=row["last_seen"],
            allowed_types=json.loads(row["allowed_types"] or "[]"),
            password=row["password"],
            can_broadcast=bool(row["can_broadcast"]),
            can_escalate=bool(row["can_escalate"]),
            can_propagate=bool(row["can_propagate"]),
            metadata=metadata,
        )

    @staticmethod
    def _metadata_to_json(metadata: object) -> str:
        """Serialize ``Client.metadata`` for storage in the ``metadata`` column.

        ``metadata`` is documented as a free-form dict; we use ``default=str``
        so callers can stash convenience values like ``datetime`` or ``UUID``
        without crashing on insert. Note that these come back as strings on
        read — the column is opaque JSON, not a typed map. Returns ``"{}"``
        for non-dict input and on any (unexpected) serialisation failure
        rather than corrupting the row.
        """
        if not isinstance(metadata, dict):
            return "{}"
        try:
            return json.dumps(metadata, default=str)
        except (TypeError, ValueError):
            return "{}"

    @staticmethod
    def _metadata_from_row(row: sqlite3.Row) -> dict:
        """Decode the ``metadata`` column into a dict, swallowing garbage.

        Returns ``{}`` for NULL, malformed JSON, or valid-JSON-that-isn't-an-object.
        Lets a single bad row not poison iteration over the table.
        """
        if "metadata" not in row.keys() or not row["metadata"]:
            return {}
        try:
            metadata = json.loads(row["metadata"])
        except (TypeError, ValueError):
            return {}
        return metadata if isinstance(metadata, dict) else {}
