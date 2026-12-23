import json
import sqlite3
import time
from pathlib import Path
from typing import Any, Optional
from config.settings import settings


class SQLiteTTLCache:
    """SQLite WAL TTL cache for external enrichment results."""

    def __init__(self, db_path: str | None = None, ttl_sec: int | None = None) -> None:
        self.db_path = Path(db_path or settings.cache_db_path)
        self.ttl_sec = ttl_sec if ttl_sec is not None else settings.cache_ttl_sec
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=10.0)
        conn.execute("PRAGMA journal_mode=WAL;")
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS cache_entries (
                    cache_key TEXT PRIMARY KEY,
                    payload_json TEXT NOT NULL,
                    expires_at REAL NOT NULL
                )
                """
            )

    def get(self, key: str) -> Optional[Any]:
        now = time.time()
        with self._connect() as conn:
            row = conn.execute(
                "SELECT payload_json, expires_at FROM cache_entries WHERE cache_key = ?",
                (key,),
            ).fetchone()
            if not row:
                return None
            payload_json, expires_at = row
            if expires_at <= now:
                conn.execute("DELETE FROM cache_entries WHERE cache_key = ?", (key,))
                return None
            return json.loads(payload_json)

    def set(self, key: str, value: Any, ttl_sec: int | None = None) -> None:
        expires_at = time.time() + (ttl_sec if ttl_sec is not None else self.ttl_sec)
        payload_json = json.dumps(value)
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO cache_entries (cache_key, payload_json, expires_at)
                VALUES (?, ?, ?)
                ON CONFLICT(cache_key) DO UPDATE SET
                    payload_json = excluded.payload_json,
                    expires_at = excluded.expires_at
                """,
                (key, payload_json, expires_at),
            )
            conn.execute(
                """
                DELETE FROM cache_entries
                WHERE cache_key NOT IN (
                    SELECT cache_key FROM cache_entries
                    ORDER BY expires_at DESC
                    LIMIT ?
                )
                """,
                (settings.cache_max_entries,),
            )
