"""Password hashing and token helpers using the standard library."""

from __future__ import annotations

import hashlib
import hmac
import os
import secrets

ITERATIONS = 600_000


def hash_password(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    salt = salt or os.urandom(16)
    return salt, hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)


def verify_password(password: str, salt: bytes, expected: bytes) -> bool:
    return hmac.compare_digest(hash_password(password, salt)[1], expected)


def new_token() -> str:
    return secrets.token_urlsafe(32)
