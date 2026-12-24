"""The server and a command can create the database file together."""
import sqlite3
import threading

import pytest
from hivemind_sqlite_database import SQLiteDB


@pytest.fixture
def path(tmp_path):
    return str(tmp_path / "clients.db")


@pytest.fixture
def writer(path):
    """Another process that has just made the file and is about to write."""
    connection = sqlite3.connect(path, isolation_level=None, check_same_thread=False)
    connection.execute("BEGIN IMMEDIATE")
    yield connection
    connection.close()


def test_the_second_process_waits_for_the_first_one(path, writer):
    release = threading.Timer(0.3, writer.execute, args=("COMMIT",))
    release.start()

    db = SQLiteDB(db_path=path)

    release.join()
    assert len(db) == 0
    assert db.conn.execute("PRAGMA journal_mode").fetchone()[0] == "wal"


def test_a_file_that_stays_locked_is_an_error(path, writer, monkeypatch):
    monkeypatch.setattr(SQLiteDB, "BUSY_TIMEOUT_MS", 100)
    with pytest.raises(sqlite3.OperationalError, match="locked"):
        SQLiteDB(db_path=path)


def test_a_damaged_file_does_not_make_it_wait(path, monkeypatch):
    with open(path, "wb") as f:
        f.write(b"not a database" * 100)
    monkeypatch.setattr("hivemind_sqlite_database.time.sleep",
                        lambda seconds: pytest.fail("it waited"))
    with pytest.raises(sqlite3.DatabaseError, match="not a database"):
        SQLiteDB(db_path=path)
