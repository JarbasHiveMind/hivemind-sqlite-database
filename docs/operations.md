# Operate the SQLite database
<!-- agent-hint
covers: how to back up, restore, inspect, move and repair the database, and how to write a backend
source: hivemind_sqlite_database/__init__.py, pyproject.toml
generated: no
verify: XDG_DATA_HOME=$(mktemp -d) XDG_CONFIG_HOME=$(mktemp -d) python3 -c 'import re,sys,json,subprocess as s; t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; o=lambda c: s.run([sys.executable,"-c",c],capture_output=True,text=True,check=True).stdout; out=dict(re.findall(r"^```python\n(.*?)^```\n\n```text\n(.*?)^```",t,re.S|re.M)); got={c: "".join(l for l in o(c).splitlines(True) if " - OVOS - " not in l) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)}; sys.exit(any(got[c]!=w for c,w in out.items()))' docs/operations.md
see: architecture.md
-->

This page covers the daily work on the database file. The records hold passwords in plain text, so protect the file and its copies.

## Look at the records

```bash
cd ~/.local/share/hivemind-core
sqlite3 -header -column clients.db "SELECT client_id, name, is_admin, last_seen FROM clients;"
```

```text
client_id   name    is_admin  last_seen
---------  -------  --------  ---------
        1  kitchen         0       -1.0
```

`hivemind-core list-clients` shows the clients with their access keys and passwords. It works with an encrypted database too. The `sqlite3` command cannot read an encrypted database.

## Back up and restore

For a plain database, use the SQLite backup command. It works while the server runs:

```bash
sqlite3 clients.db ".backup backup.db"
```

For an encrypted database, stop hivemind-core and copy `clients.db`. If `clients.db-wal` exists, copy it too.

To restore, stop hivemind-core. Delete `clients.db-wal` and `clients.db-shm` if they are there. Copy the backup over `clients.db` and start hivemind-core.

## Move between backends

To copy a JSON store into SQLite, use hivemind-core:

```bash
hivemind-core migrate-db
```

This command leaves the source in place and does not change `server.json`. Set the new `database.module`, then restart. It reads only the default `name` and `subfolder` and no password.

For other cases, use this script and change the two plugin names and their arguments:

```python
from hivemind_plugin_manager import DatabaseFactory

src = DatabaseFactory.create("hivemind-json-db-plugin")
dst = DatabaseFactory.create("hivemind-sqlite-db-plugin")
for client in src:
    dst.add_item(client)
dst.commit()
print(len(src), len(dst))
```

Copy every record, revoked ones included. hivemind-core gives a new client the record count plus one as its `client_id`. If you leave records out, a new client can replace an old one. A Redis source does not list revoked clients, so this script leaves them out ([hivemind-redis-database issue 64](https://github.com/JarbasHiveMind/hivemind-redis-database/issues/64)).

## Revoke a client on a running server

`hivemind-core delete-client` changes the file. The server reads the file at each lookup, so the revoke needs no restart.

## Troubleshooting

| Symptom | Cause and action |
| :--- | :--- |
| `file is not a database` | The passphrase is wrong or missing, or you set one for a plain database. |
| `ImportError: sqlcipher3 is required` | Install the `cipher` extra. |
| `ValueError: password must be non-empty` | Remove `password` or give it a value. |
| `RuntimeError: Database schema version ... is newer` | A later hivemind-plugin-manager wrote the file. Upgrade the packages. |
| `KeyError: 'hivemind-sqlite-db-plugin' not found` | The package is not installed in the environment that runs hivemind-core. |

## Authoring a database backend plugin

A backend is a subclass of `AbstractDB`. It must give these four methods. `commit`, `sync` and `migrate` have defaults.

```python
from dataclasses import dataclass
from typing import Iterable, List, Union

from hivemind_plugin_manager.database import AbstractDB, Client


@dataclass
class MyDB(AbstractDB):
    def add_item(self, client: Client) -> bool: ...
    def search_by_value(self, key: str, val: Union[str, bool, int, float]) -> List[Client]: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterable[Client]: ...
```

Register the class in `pyproject.toml`:

```toml
[project.entry-points."hivemind.database"]
"my-db-plugin" = "my_package:MyDB"
```

`DatabaseFactory.create("my-db-plugin")` then finds it. A backend on a server is a subclass of `AbstractRemoteDB`, which adds `host` and `port`.

---
[← Configuration](configuration.md) · [Home](index.md) · [Architecture →](architecture.md)
