from __future__ import annotations

from aiogram import F, Router
from aiogram.types import Message

from bot_app.services.exchange import ExchangeRateService


router = Router()


@router.message(F.text == "Курс валют")
async def handle_exchange_rates(
    message: Message,
    exchange_service: ExchangeRateService,
):
    try:
        rates = await exchange_service.fetch_rates()
    except Exception as exc:
        await message.answer(f"Не удалось получить курс валют: {exc}")
        return

    await message.answer(
        f"1 USD = {rates.usd_to_rub:.2f} RUB\n"
        f"1 EUR = {rates.eur_to_rub:.2f} RUB"
    )

