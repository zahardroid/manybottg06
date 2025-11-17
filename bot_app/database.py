from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

import aiosqlite


CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    telegram_id INTEGER UNIQUE NOT NULL,
    name TEXT NOT NULL,
    category1 TEXT,
    expenses1 REAL,
    category2 TEXT,
    expenses2 REAL,
    category3 TEXT,
    expenses3 REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""


@dataclass(slots=True)
class UserProfile:
    telegram_id: int
    name: str
    category1: Optional[str] = None
    expenses1: Optional[float] = None
    category2: Optional[str] = None
    expenses2: Optional[float] = None
    category3: Optional[str] = None
    expenses3: Optional[float] = None


class Database:
    def __init__(self, path: str):
        self._path = path
        self._conn: Optional[aiosqlite.Connection] = None

    async def connect(self) -> None:
        if self._conn:
            return
        self._conn = await aiosqlite.connect(self._path)
        self._conn.row_factory = aiosqlite.Row
        await self._conn.execute(CREATE_USERS_TABLE)
        await self._conn.commit()

    async def close(self) -> None:
        if self._conn:
            await self._conn.close()
            self._conn = None

    async def _execute(self, query: str, *params: Any) -> aiosqlite.Cursor:
        if not self._conn:
            raise RuntimeError("Database connection is not initialized")
        cursor = await self._conn.execute(query, params)
        await self._conn.commit()
        return cursor

    async def fetch_user(self, telegram_id: int) -> Optional[UserProfile]:
        if not self._conn:
            raise RuntimeError("Database connection is not initialized")
        cursor = await self._conn.execute(
            "SELECT * FROM users WHERE telegram_id = ?",
            (telegram_id,),
        )
        row = await cursor.fetchone()
        if not row:
            return None
        return UserProfile(
            telegram_id=row["telegram_id"],
            name=row["name"],
            category1=row["category1"],
            expenses1=row["expenses1"],
            category2=row["category2"],
            expenses2=row["expenses2"],
            category3=row["category3"],
            expenses3=row["expenses3"],
        )

    async def create_user(self, telegram_id: int, name: str) -> None:
        await self._execute(
            """
            INSERT INTO users (telegram_id, name)
            VALUES (?, ?)
            ON CONFLICT(telegram_id) DO UPDATE SET name = excluded.name
            """,
            telegram_id,
            name,
        )

    async def update_finances(self, telegram_id: int, data: dict[str, Any]) -> None:
        if not self._conn:
            raise RuntimeError("Database connection is not initialized")
        payload = {
            "category1": data.get("category1"),
            "expenses1": data.get("expenses1"),
            "category2": data.get("category2"),
            "expenses2": data.get("expenses2"),
            "category3": data.get("category3"),
            "expenses3": data.get("expenses3"),
            "telegram_id": telegram_id,
        }
        await self._conn.execute(
            """
            UPDATE users SET
                category1 = :category1,
                expenses1 = :expenses1,
                category2 = :category2,
                expenses2 = :expenses2,
                category3 = :category3,
                expenses3 = :expenses3
            WHERE telegram_id = :telegram_id
            """,
            payload,
        )
        await self._conn.commit()


