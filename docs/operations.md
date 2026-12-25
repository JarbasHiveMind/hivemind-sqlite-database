# Operate the SQLite database
<!-- agent-hint
covers: how to back up, restore, inspect, move and repair the database, and how to write a backend
source: hivemind_sqlite_database/__init__.py, pyproject.toml
generated: no
verify: XDG_DATA_HOME=$(mktemp -d) XDG_CONFIG_HOME=$(mktemp -d) python3 -c 'import re,sys,json,subprocess as s; t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; o=lambda c: s.run([sys.executable,"-c",c],capture_output=True,text=True,check=True).stdout; out=dict(re.findall(r"^```python\n(.*?)^```\n\n```text\n(.*?)^```",t,re.S|re.M)); got={c: "".join(l for l in o(c).splitlines(True) if " - OVOS - " not in l) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)}; sys.exit(any(got[c]!=w for c,w in out.items()))' docs/operations.md
see: architecture.md
-->

This page covers the daily work on the database file.

## Protect the file

The records hold passwords in plain text. The plugin does not set the mode of the file. With a umask of `022`, SQLite creates it with mode `0644`, which lets other users read it. Restrict the file and each copy:

```bash
chmod 600 ~/.local/share/hivemind-core/clients.db*
```

## Look at the records

```bash
cd ~/.local/share/hivemind-core
sqlite3 -header -column clients.db "SELECT client_id, name, is_admin, last_seen FROM clients;"
```

A `last_seen` of `-1` means that the server has not recorded a message from the client, or that the client is revoked. `hivemind-core list-clients` shows the clients with their access keys and passwords. A revoked record shows `revoked` as its access key. The command works with an encrypted database too. The `sqlite3` command cannot read an encrypted database.

## Back up and restore

For a plain database, use the SQLite backup command. It works while the server runs:

```bash
sqlite3 clients.db ".backup backup.db"
```

For an encrypted database, stop hivemind-core and copy `clients.db`. If `clients.db-wal` exists, copy it too.

To restore, stop hivemind-core. Delete `clients.db-wal` and `clients.db-shm` if they are there. Copy the backup over `clients.db`. If the backup has a `-wal` file, copy it to `clients.db-wal`. Then start hivemind-core.

## Move between backends

To copy a JSON store into SQLite, use hivemind-core:

```bash
hivemind-core migrate-db
```

This command leaves the source in place and does not change `server.json`. Set `database.module` to `hivemind-sqlite-db-plugin`, then restart.

- The command uses the default `name` and `subfolder` and no password, for the source and the target.
- It does not read an encrypted JSON store (`clients.ejson`). It reads `clients.json`, so it copies no client, or the clients of a plain file that is still there.
- It copies nothing when the target holds a different client under the same id, or the same access key under a different id. It names the ids.
- `--replace` replaces those clients. An access key that you revoked in the target can then work again.
- A client that the target already holds keeps the values of the target, unless you use `--replace`.

Check the count in the `Migrated` line.

For other cases, stop hivemind-core and use this script in its environment. Change the two plugin names and their arguments:

```python
from hivemind_plugin_manager import DatabaseFactory

src = DatabaseFactory.create("hivemind-json-db-plugin")
dst = DatabaseFactory.create("hivemind-sqlite-db-plugin")
for client in src:
    dst.add_item(client)
dst.commit()
print(len(src), len(dst))
```

The script replaces a target record that has the same `client_id`, without a warning. Use an empty target, or back it up first. With an empty target, the two printed numbers must be equal.

Copy every record, revoked ones included. hivemind-core gives an added client the record count plus one as its `client_id`. If you leave records out, an added client can replace an old one. A Redis source lists its revoked clients from hivemind-redis-database 0.1.3a1.

## Revoke a client on a running server

```bash
hivemind-core delete-client 1
```

The `1` is the client id. The command asks for a confirmation, and `--yes` skips it.

The revoke needs no restart. hivemind-core keeps the record of a connected client for up to 5 seconds. After that time, the next message from the revoked client closes its connection. hivemind-core 5.4.17a1 and later also checks all connected clients every `revoke_check_interval` seconds (`30` by default). Thus an idle revoked client loses its connection too. The server refuses a connection that uses the revoked key.

A grant with `hivemind-core allow-msg <type> <client id>` also takes effect without a restart.

## Add clients

Run one `add-client` command at a time. hivemind-core takes the id of an added client from the record count and stores it with `add_item`. Two commands that run together can take the same id, and one client then replaces the other. The method `insert_item` prevents this, but hivemind-core 5.4.22a1 does not call it.

## Troubleshooting

| Symptom | Cause and action |
| :--- | :--- |
| `file is not a database` | The passphrase is wrong or missing, you set one for a plain database, or the file is damaged. The log line `Failed to open` gives the path. |
| `ImportError: sqlcipher3 is required` | Install the `cipher` extra. |
| `ValueError: password must be non-empty` | Remove `password` or give it a value. |
| `RuntimeError: Database schema version ... is newer` | A later hivemind-plugin-manager wrote the file. Upgrade the packages. |
| `'hivemind-sqlite-db-plugin' not found` (a `KeyError`) | The package is not installed in the environment that runs hivemind-core, or it fails to import. |
| `the database did not save the change` | hivemind-core could not write the file. Check the file permissions and the free disk space. |

## Authoring a database backend plugin

A backend is a subclass of `AbstractDB`. It must give the four methods in this example. The other methods of `AbstractDB` have defaults. The defaults of `insert_item`, `replace_item_if_unchanged` and `touch_item` are not safe when two processes write. If two processes can open your backend, override the three methods and set `atomic_writes = True`.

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

Follow two rules that hivemind-core depends on:

- `__len__` and `__iter__` include revoked records. hivemind-core takes the next `client_id` from the count.
- A failed read raises an exception. An empty result tells hivemind-core that the client does not exist.

---
[← Configuration](configuration.md) · [Home](index.md) · [Architecture →](architecture.md)
