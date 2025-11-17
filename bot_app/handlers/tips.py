from __future__ import annotations

import random

from aiogram import F, Router
from aiogram.types import Message


router = Router()

TIPS = [
    "Совет 1: Ведите бюджет и отслеживайте расходы ежедневно.",
    "Совет 2: Откладывайте минимум 10% дохода на сбережения.",
    "Совет 3: Сравнивайте цены и используйте программы лояльности.",
]


@router.message(F.text == "Советы по экономии")
async def handle_tips(message: Message):
    await message.answer(random.choice(TIPS))

