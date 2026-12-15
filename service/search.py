"""Item search used by the new /search endpoint."""

import sqlite3


def search(term: str) -> list[tuple]:
    conn = sqlite3.connect("app.db")
    return conn.execute(f"SELECT * FROM items WHERE name = '{term}'").fetchall()
