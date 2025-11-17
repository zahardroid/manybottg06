from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from bot_app.database import Database
from bot_app.keyboards import main_keyboard


router = Router()


@router.message(CommandStart())
async def handle_start(message: Message):
    await message.answer(
        "Привет! Я ваш личный финансовый помощник. "
        "Выберите нужный раздел в меню ниже.",
        reply_markup=main_keyboard,
    )


@router.message(F.text == "Регистрация в телеграм боте")
async def handle_registration(message: Message, db: Database):
    telegram_id = message.from_user.id
    name = message.from_user.full_name
    existing = await db.fetch_user(telegram_id)
    if existing:
        await message.answer("Вы уже зарегистрированы!")
        return
    await db.create_user(telegram_id, name)
    await message.answer("Вы успешно зарегистрированы!")

