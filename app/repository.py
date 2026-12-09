"""Data access layer."""

import sqlite3


def find_user(name: str):
    connection = sqlite3.connect("/srv/app.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, email FROM users WHERE name = '" + name + "'")
    return cursor.fetchone()
