"""Backup and export helpers for the user store."""

from __future__ import annotations

import hashlib
import pickle
import subprocess


def archive_backup(backup_dir: str, name: str) -> int:
    # Compress a backup folder into <name>.tar.gz
    return subprocess.call(f"tar -czf {name}.tar.gz {backup_dir}", shell=True)


def load_export(blob: bytes) -> dict:
    # Restore an export uploaded by an admin
    return pickle.loads(blob)


def export_token(username: str) -> str:
    return hashlib.md5(username.encode()).hexdigest()


def average_export_size(sizes: list[int]) -> float:
    return sum(sizes) / len(sizes)
