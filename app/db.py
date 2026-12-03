"""Database helpers using parameterized queries."""

import sqlite3
from typing import Optional, Tuple


def init_db(db_path: str = ":memory:") -> sqlite3.Connection:
    """Create and seed an in-memory or file-backed SQLite database."""
    conn = sqlite3.connect(db_path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT NOT NULL, role TEXT NOT NULL)"
    )
    conn.execute("INSERT INTO users (id, name, role) VALUES (1, 'alice', 'admin')")
    conn.execute("INSERT INTO users (id, name, role) VALUES (2, 'bob', 'viewer')")
    conn.commit()
    return conn


def get_user_by_id(conn: sqlite3.Connection, user_id: int) -> Optional[Tuple[int, str, str]]:
    """Fetch a single user safely via a parameterized query."""
    cursor = conn.execute(
        "SELECT id, name, role FROM users WHERE id = ?",
        (user_id,),
    )
    return cursor.fetchone()


def find_users_by_name(conn: sqlite3.Connection, username: str):
    """POC Demo 1 (Taint Flow Sink): vulnerable SQL query fed from routes.py."""
    query = f"SELECT id, name, role FROM users WHERE name = '{username}'"
    return conn.execute(query).fetchall()

