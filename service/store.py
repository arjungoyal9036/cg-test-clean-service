"""Tiny parameterised data access layer."""

from __future__ import annotations

import sqlite3
from contextlib import closing


def find_user(conn: sqlite3.Connection, username: str) -> tuple | None:
    with closing(conn.cursor()) as cur:
        cur.execute("SELECT id, username FROM users WHERE username = ?", (username,))
        return cur.fetchone()


def add_user(conn: sqlite3.Connection, username: str) -> int:
    with conn:
        cur = conn.execute("INSERT INTO users (username) VALUES (?)", (username,))
        return int(cur.lastrowid)
