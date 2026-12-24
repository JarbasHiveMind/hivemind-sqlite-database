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

hivemind-core installs this package as a dependency:

```bash
uv pip install --prerelease=allow hivemind-core
```

For an encrypted database, add the `cipher` extra: `uv pip install --prerelease=allow "hivemind-sqlite-database[cipher]"`.

Keep the `--prerelease=allow` flag, because these pages describe the prereleases. hivemind-core needs Python 3.11 or later.

## Quickstart

Add a client on a server that has no clients:

```bash
hivemind-core add-client --name kitchen --access-key kitchen-key \
  --password "correct horse battery staple" \
  --allow ovos.utterance.handle --allow recognizer_loop:utterance
```

```text
Database backend: SQLiteDB
Credentials added to database!

Node ID: 1
Admin Privileges: False
Friendly Name: kitchen
Access Key: kitchen-key
Password: correct horse battery staple
Allowed Message Types: ovos.utterance.handle, recognizer_loop:utterance
```

The command also prints log lines. The output here leaves them out. Without `--allow`, the client cannot send any message. To start the server and connect a satellite, see the [HiveMind quick start](https://jarbashivemind.github.io/HiveMind-community-docs/quickstart/).

The records are in `~/.local/share/hivemind-core/clients.db`.

## Select the backend

SQLite is the default backend of hivemind-core. This block in `~/.config/hivemind-core/server.json` selects it:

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

Restart hivemind-core after you change the backend.

Without a `database` block, hivemind-core selects the JSON backend when `clients.json` exists and `clients.db` does not. [Operations](docs/operations.md#move-between-backends) shows how to move.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Overview](docs/index.md) | A Python example and a comparison of the three database backends |
| [Configuration](docs/configuration.md) | Parameters, file paths and encryption |
| [Operations](docs/operations.md) | File protection, backup, restore, moves between backends, revoke and troubleshooting |
| [Architecture](docs/architecture.md) | Table layout, threads, schema migration and methods |
| [Database backends](https://jarbashivemind.github.io/HiveMind-community-docs/concepts/databases/) | The backends of a HiveMind server, in the HiveMind community docs |

## License

Apache 2.0.
