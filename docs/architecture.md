# SQLite database architecture
<!-- agent-hint
covers: the table layout, the thread model, the schema migration and the methods
source: hivemind_sqlite_database/__init__.py, pyproject.toml
generated: no
verify: XDG_DATA_HOME=$(mktemp -d) XDG_CONFIG_HOME=$(mktemp -d) python3 -c 'import re,sys,json,subprocess as s; t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; o=lambda c: s.run([sys.executable,"-c",c],capture_output=True,text=True,check=True).stdout; out=dict(re.findall(r"^```python\n(.*?)^```\n\n```text\n(.*?)^```",t,re.S|re.M)); got={c: "".join(l for l in o(c).splitlines(True) if " - OVOS - " not in l) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)}; sys.exit(any(got[c]!=w for c,w in out.items()))' docs/architecture.md
see: index.md
-->

`SQLiteDB` implements the `AbstractDB` contract of [hivemind-plugin-manager](https://github.com/JarbasHiveMind/hivemind-plugin-manager) on `sqlite3`, or on `sqlcipher3` when a password is set. Its entry point is `hivemind-sqlite-db-plugin` in the `hivemind.database` group.

## Table

```sql
CREATE TABLE clients (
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
);
CREATE INDEX idx_clients_api_key ON clients(api_key);
```

`allowed_types` and `metadata` hold JSON text. The three blacklist columns stay empty; blacklists are in `metadata`. A lookup by `api_key` or `client_id` uses an index. A search on another column reads the whole table. hivemind-core also stores the pinned public keys of a client in `metadata`, as `noise_pubkey` and `intercom_pubkey`.

## Threads and processes

The database uses WAL journal mode, so readers do not block the writer. WAL mode adds `<name>.db-wal` and `<name>.db-shm` next to the file. Each thread has its own connection. Each `SQLiteDB` object has a lock that lets one of its threads write at a time. A connection waits up to 10 seconds for a file lock that another connection holds.

`insert_item`, `replace_item_if_unchanged` and `touch_item` are safe when two processes write at the same time. Each one reads, compares and writes in one transaction that no other writer can enter. `add_item` and `update_item` replace the whole row, so they can undo a change that another process made after the read. For servers on more than one machine, use the Redis backend.

## Schema migration

The schema version of a file is in `PRAGMA user_version`. The target version is `AbstractDB.SCHEMA_VERSION` of hivemind-plugin-manager. It is `2` in the releases that hivemind-core installs. At start, the plugin migrates an older database. The rows and the version change in one transaction. The plugin also adds the `metadata` column to a table that does not have it.

The step from version 1 to version 2 moves `intent_blacklist` and `skill_blacklist` into `metadata`, keeps a value that is there already, and removes `message_blacklist`. A database with a higher version stops the plugin with a `RuntimeError`.

```python
from hivemind_sqlite_database import SQLiteDB

db = SQLiteDB(db_path=":memory:")
print(db.conn.execute("PRAGMA user_version").fetchone()[0])
```

```text
2
```

To read the version of a stored plain database:

```bash
sqlite3 ~/.local/share/hivemind-core/clients.db "PRAGMA user_version;"
```

## Methods

| Method | Behaviour |
| :--- | :--- |
| `add_item(client)` | Inserts or replaces the row and commits. |
| `insert_item(client)` | Stores a client under a new id and returns the id. Raises `KeyInUseError` when a client holds the access key. |
| `replace_item_if_unchanged(old, new)` | Writes `new` when the record still equals `old`, `last_seen` excepted. Returns `False` when it changed. Raises `KeyInUseError` when another client holds the new access key. |
| `touch_item(client_id, api_key, last_seen)` | Writes `last_seen` when the record holds the access key. |
| `delete_item(client)` | Replaces the row with a revoked record (`api_key="revoked"`). The id is not used again. |
| `update_item(client)` | Same as `add_item`. |
| `replace_item(old, new)` | Revokes `old`, then adds `new`. |
| `search_by_value(column, value)` | Returns the rows with an exact match. A name that is not a column returns `[]`. |
| `get_client_by_id`, `get_client_by_api_key`, `refresh` | Return one client or `None`. |
| `len(db)`, iteration | Count and list all rows, revoked ones included. |
| `commit()` | Commits the connection of the calling thread. |
| `close()` | Closes the connection of the calling thread. |

## Errors

The plugin logs each database error with the file path.

- A failed write returns `False`. This applies to `add_item`, `update_item`, `delete_item` and `commit()`. `insert_item`, `replace_item_if_unchanged` and `touch_item` raise when the write fails. `replace_item` returns only the result of the write of `new`. A failed revoke of `old` appears only in the log.
- A failed open or a failed migration raises.
- A failed read raises. This applies to the searches, the lookups, `len(db)` and iteration. The exception is `sqlite3.Error`, or `sqlcipher3.Error` for an encrypted database.

A failed read is not an empty result, because an empty result tells hivemind-core that the client does not exist.

---
[← Operations](operations.md) · [Home](index.md)
