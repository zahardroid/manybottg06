from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True, slots=True)
class Settings:
    bot_token: str
    database_path: Path = Path("data") / "bot.sqlite3"
    exchange_api_key: str | None = None
    exchange_base_currency: str = "USD"
    exchange_api_url: str = "https://v6.exchangerate-api.com/v6/{api_key}/latest/{base}"

    @classmethod
    def from_env(cls) -> "Settings":
        token = os.getenv("BOT_TOKEN")
        if not token:
            raise RuntimeError("Environment variable BOT_TOKEN is required")
        api_key = os.getenv("EXCHANGE_API_KEY")
        db_dir = Path(os.getenv("DB_DIR", "data"))
        db_dir.mkdir(parents=True, exist_ok=True)
        return cls(
            bot_token=token,
            database_path=db_dir / os.getenv("DB_FILE", "bot.sqlite3"),
            exchange_api_key=api_key,
        )


settings = Settings.from_env()

