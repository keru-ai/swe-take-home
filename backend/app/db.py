import os
import sqlite3
from pathlib import Path
from typing import Generator

_default_path = Path(__file__).resolve().parent.parent.parent / "db" / "kepler_takehome.sqlite"
DB_PATH = os.environ.get("DATABASE_PATH", str(_default_path))


def get_db() -> Generator[sqlite3.Connection, None, None]:
    """FastAPI dependency that yields a SQLite connection.

    Usage:
        @router.get("/example")
        def example(db: sqlite3.Connection = Depends(get_db)):
            cursor = db.execute("SELECT ...")
            rows = cursor.fetchall()
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        yield conn
    finally:
        conn.close()
