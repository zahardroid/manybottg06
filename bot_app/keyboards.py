from __future__ import annotations

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Регистрация в телеграм боте"),
            KeyboardButton(text="Курс валют"),
        ],
        [
            KeyboardButton(text="Советы по экономии"),
            KeyboardButton(text="Личные финансы"),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите нужный раздел",
)

