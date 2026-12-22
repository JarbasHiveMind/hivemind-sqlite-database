# hivemind-sqlite-database
<!-- agent-hint
covers: what the package is, how to install it and select it in hivemind-core
source: hivemind_sqlite_database/__init__.py, pyproject.toml
generated: no
verify: XDG_DATA_HOME=$(mktemp -d) XDG_CONFIG_HOME=$(mktemp -d) python3 -c 'import re,sys,json,subprocess as s; t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; o=lambda c: s.run([sys.executable,"-c",c],capture_output=True,text=True,check=True).stdout; out=dict(re.findall(r"^```python\n(.*?)^```\n\n```text\n(.*?)^```",t,re.S|re.M)); got={c: "".join(l for l in o(c).splitlines(True) if " - OVOS - " not in l) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)}; sys.exit(any(got[c]!=w for c,w in out.items()))' README.md
see: docs/index.md
-->

A client database for [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) that keeps the client records in one SQLite file. It is the default backend of hivemind-core.

## Install

```bash
uv pip install --prerelease=allow hivemind-sqlite-database
```

For an encrypted database, install the `cipher` extra: `uv pip install --prerelease=allow "hivemind-sqlite-database[cipher]"`. hivemind-core needs Python 3.11 or later.

## Quickstart

```bash
uv pip install --prerelease=allow hivemind-core hivemind-sqlite-database
hpm set database hivemind-sqlite-db-plugin
hivemind-core add-client --name kitchen --access-key kitchen-key \
  --password "correct horse battery staple" --allow ovos.utterance.handle
```

```text
Set HiveMindPluginTypes.DATABASE to hivemind-sqlite-db-plugin.
Database backend: SQLiteDB
Credentials added to database!

Node ID: 1
Admin Privileges: False
Friendly Name: kitchen
Access Key: kitchen-key
Password: correct horse battery staple
Allowed Message Types: ovos.utterance.handle
```

The commands also print log lines. The output here leaves them out.

`hpm set` writes the choice to `~/.config/hivemind-core/server.json`. You can also write it by hand:

```json
{
  "database": {
    "module": "hivemind-sqlite-db-plugin",
    "hivemind-sqlite-db-plugin": {
      "name": "clients",
      "subfolder": "hivemind-core"
    }
  }
}
```

Restart hivemind-core after you change the backend. The records are in `~/.local/share/hivemind-core/clients.db`.

hivemind-core keeps the JSON backend as its default when `clients.json` exists and `clients.db` does not. [Operations](docs/operations.md#move-between-backends) shows how to move.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Overview](docs/index.md) | A Python example and a comparison of the three database backends |
| [Configuration](docs/configuration.md) | Parameters, file paths and encryption |
| [Operations](docs/operations.md) | Backup, restore, moves between backends, troubleshooting and a new backend |
| [Architecture](docs/architecture.md) | Table layout, threads, schema migration and methods |

## License

Apache 2.0.
