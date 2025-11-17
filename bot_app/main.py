from __future__ import annotations

import asyncio
import logging

from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware, Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from bot_app.config import settings
from bot_app.database import Database
from bot_app.handlers import setup_routers
from bot_app.middlewares.db import DatabaseMiddleware
from bot_app.services.exchange import ExchangeRateService


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)


async def main():
    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode="HTML"),
    )
    dp = Dispatcher(storage=MemoryStorage())

    database = Database(str(settings.database_path))
    await database.connect()

    exchange_service = ExchangeRateService(
        api_url_template=settings.exchange_api_url,
        api_key=settings.exchange_api_key,
        base_currency=settings.exchange_base_currency,
    )

    dp.message.middleware(DatabaseMiddleware(database))
    dp.message.middleware(
        ServiceMiddleware({"exchange_service": exchange_service})
    )

    dp.include_router(setup_routers())

    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()
        await database.close()


class ServiceMiddleware(BaseMiddleware):
    """Injects reusable services into handler data."""

    def __init__(self, services: dict[str, object]):
        self._services = services

    async def __call__(
        self,
        handler: Callable[..., Awaitable[Any]],
        event: Any,
        data: Dict[str, Any],
    ) -> Any:
        data.update(self._services)
        return await handler(event, data)


if __name__ == "__main__":
    asyncio.run(main())

