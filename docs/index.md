# hivemind-sqlite-database documentation
<!-- agent-hint
covers: the reading order of the docs, a library example and the choice of backend
source: hivemind_sqlite_database/__init__.py, pyproject.toml
generated: no
verify: XDG_DATA_HOME=$(mktemp -d) XDG_CONFIG_HOME=$(mktemp -d) python3 -c 'import re,sys,json,subprocess as s; t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; o=lambda c: s.run([sys.executable,"-c",c],capture_output=True,text=True,check=True).stdout; out=dict(re.findall(r"^```python\n(.*?)^```\n\n```text\n(.*?)^```",t,re.S|re.M)); got={c: "".join(l for l in o(c).splitlines(True) if " - OVOS - " not in l) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)}; sys.exit(any(got[c]!=w for c,w in out.items()))' docs/index.md
see: configuration.md
-->

Keep the client records of a HiveMind server in one SQLite file, with optional encryption.

The default file is `~/.local/share/hivemind-core/clients.db`.

## Quickstart

```bash
uv pip install --prerelease=allow hivemind-sqlite-database
```

The example adds a client, revokes it and reads the record. It writes `~/.local/share/hivemind-core/example.db`.

```python
from hivemind_plugin_manager import DatabaseFactory
from hivemind_plugin_manager.database import Client

db = DatabaseFactory.create("hivemind-sqlite-db-plugin", name="example")
db.add_item(Client(client_id=1, api_key="hall-key", name="hall",
                   allowed_types=["ovos.utterance.handle"]))
db.commit()

found = db.get_client_by_api_key("hall-key")
print(found.client_id, found.name, found.allowed_types)

db.delete_item(found)  # revoke
db.commit()
print(db.get_client_by_api_key("hall-key"))
print(db.get_client_by_id(1).api_key, len(db))
```

```text
1 hall ['ovos.utterance.handle']
None
revoked 1
```

The commands also print log lines. The output here leaves them out.

## Pages

| Page | What you get there |
| :--- | :--- |
| [Configuration](configuration.md) | Select the backend, set paths and encryption |
| [Operations](operations.md) | Protect, back up, restore and move the database, revoke a client, troubleshoot |
| [Architecture](architecture.md) | Table layout, threads, migration and methods |

## Which database backend

| | JSON | SQLite | Redis |
| :--- | :--- | :--- | :--- |
| Package | [`hivemind-json-db-plugin`](https://github.com/JarbasHiveMind/hivemind-json-db-plugin) | [`hivemind-sqlite-database`](https://github.com/JarbasHiveMind/hivemind-sqlite-database) | [`hivemind-redis-database`](https://github.com/JarbasHiveMind/hivemind-redis-database) |
| `database.module` | `hivemind-json-db-plugin` | `hivemind-sqlite-db-plugin` | `hivemind-redis-db-plugin` |
| Storage | one JSON file | one SQLite file | a Redis server or cluster |
| Encryption at rest | optional, with `password` | optional, SQLCipher | none in the plugin |
| Installed with hivemind-core | yes | yes | no |
| Default in hivemind-core | only when `clients.json` exists and `clients.db` does not | yes | no |

With each backend, a running server applies a revoke from the command line without a restart. hivemind-core keeps the record of a connected client for up to 5 seconds. With Redis, an `api_key_cache_ttl` above `0` lets a revoked key connect until the cache entry expires. These facts apply to hivemind-json-db-plugin 0.0.8a1 and hivemind-redis-database 0.1.3a1 or later.

