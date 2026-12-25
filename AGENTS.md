# AGENTS.md: `hivemind-sqlite-database`

A client database for hivemind-core that keeps the client records in one SQLite
file, encrypted with SQLCipher when a password is set. It implements the
`AbstractDB` contract of hivemind-plugin-manager. The entry point is
`hivemind-sqlite-db-plugin` in the `hivemind.database` group. User docs start at
`docs/index.md`.

## Map

- `hivemind_sqlite_database/__init__.py`: the `SQLiteDB` dataclass, all the logic.
- `hivemind_sqlite_database/version.py`: written by the release workflow. Do not edit.
- `tests/test_sqlitedb.py`: unit tests. `tests/e2e/`: tests with hivemind-core.
- `docs/`: `index.md`, `configuration.md`, `operations.md`, `architecture.md`.

## Set up and test

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test,cipher]"
.venv/bin/python -m pytest tests -q
```

Lint is Ruff, through the shared `lint.yml` workflow. `cipher-tests.yml` runs
`tests/test_sqlitedb.py` with SQLCipher. `policy-e2e.yml` installs the
`integration` extra and runs `tests/e2e/test_policy_migration_e2e.py`.

## Rules for the code

- hivemind-core resolves access keys through this class. A failed read raises.
  An empty result tells hivemind-core that the client does not exist. A count of
  `0` gives the next client an id that is in use.
- A failed `insert_item`, `replace_item_if_unchanged` or `touch_item` raises.
  Another failed write or commit returns `False`. `replace_item`, from `AbstractDB`,
  returns only the result of the write of the new record.
- Catch `_DB_ERRORS`, which holds the errors of `sqlite3` and `sqlcipher3`, and
  log the file name.
- Never return a default or permissive record.
- `_VALID_COLUMNS` gates the column name that `search_by_value` puts into SQL.
  Do not relax it.
- Access fields (`can_broadcast`, `can_escalate`, `can_propagate`,
  `allowed_types`, `metadata`) must survive `add_item` and a read.
- A write takes `_write_lock`.
- Do not write the three legacy blacklist columns again.
- `SCHEMA_VERSION` is read with `getattr`, for an older hivemind-plugin-manager.
- A regression test fails before the fix and passes after it.

## Rules for dependencies and git

- Use `uv`. Use floor pins, no lockfile, no install from git.
- `hivemind-plugin-manager<1.0.0` is the existing cap.
- Work on a branch from `dev`. Open a draft pull request into `dev`.
- Use conventional commits. `feat:` is only for a feature that a user can see.
- Each pull request body starts with the AI disclosure line when an agent wrote it.
