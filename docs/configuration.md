# Configure the SQLite database
<!-- agent-hint
covers: how to select the backend and which parameters it takes
source: hivemind_sqlite_database/__init__.py, pyproject.toml
generated: no
verify: XDG_DATA_HOME=$(mktemp -d) XDG_CONFIG_HOME=$(mktemp -d) python3 -c 'import re,sys,json,subprocess as s; t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; o=lambda c: s.run([sys.executable,"-c",c],capture_output=True,text=True,check=True).stdout; out=dict(re.findall(r"^```python\n(.*?)^```\n\n```text\n(.*?)^```",t,re.S|re.M)); got={c: "".join(l for l in o(c).splitlines(True) if " - OVOS - " not in l) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)}; sys.exit(any(got[c]!=w for c,w in out.items()))' docs/configuration.md
see: operations.md
-->

This page tells you how to select the backend, where it puts the file and how to encrypt the file.

## Example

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

Put this block in `~/.config/hivemind-core/server.json`, then restart hivemind-core. When the server starts for the first time (`hivemind-core listen`) and this file does not exist, it writes the file with a `database` block. That block selects SQLite, unless `clients.json` exists and `clients.db` does not.

## Parameters

| Parameter | Default | Effect |
| :--- | :--- | :--- |
| `name` | `"clients"` | File name without the extension. |
| `subfolder` | `"hivemind-core"` | Folder below `$XDG_DATA_HOME`. |
| `password` | `None` | Encrypts the database with SQLCipher. An empty string raises `ValueError`. |
| `db_path` | `None` | A full path that replaces the computed path. `":memory:"` keeps the database in memory, for tests. |

The keys of the `hivemind-sqlite-db-plugin` block go to `SQLiteDB` as keyword arguments. An unknown key raises `TypeError`. `DatabaseFactory.create` passes only `name`, `subfolder` and `password`. To set `db_path` from Python, call `SQLiteDB(db_path=...)`.

## Paths

The database is `$XDG_DATA_HOME/<subfolder>/<name>.db`. When `XDG_DATA_HOME` is not set, the root is `~/.local/share`. The plugin creates the folder.

To use a different file, set `db_path`, `name`, `subfolder` or `XDG_DATA_HOME`. The plugin does not move an existing file. Set `XDG_DATA_HOME` for the server and for each `hivemind-core` command.

Give two servers on one host different files. For servers that share one client list, use the Redis backend.

## Encryption

Install the extra in the environment that runs hivemind-core:

```bash
uv pip install --prerelease=allow "hivemind-sqlite-database[cipher]"
```

The extra installs `sqlcipher3`. Its wheels for Linux, macOS and Windows hold SQLCipher. On another platform, the installer builds the package from its source, which includes SQLCipher.

```json
{
  "database": {
    "module": "hivemind-sqlite-db-plugin",
    "hivemind-sqlite-db-plugin": {
      "name": "clients",
      "password": "a long passphrase of your own"
    }
  }
}
```

SQLCipher encrypts the file with AES-256. The plugin passes the passphrase to it with `PRAGMA key`.

- An encrypted database opens only with its passphrase. A wrong or missing passphrase fails with `file is not a database`.
- The plugin cannot encrypt an existing plain database, and it cannot change a passphrase.
- You cannot recover a lost passphrase.
- `server.json` holds the passphrase. Restrict who can read that file. `hivemind-core print-config` prints the passphrase.

To move plain records into an encrypted database, use the script in [Operations](operations.md#move-between-backends). Set both plugin names to `hivemind-sqlite-db-plugin`. Give the target a second `name` and the `password`. Then set the same `name` and `password` in `server.json`.

---
[Home](index.md) · [Operations →](operations.md)
