from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from bot_app.database import Database


router = Router()


class FinancesForm(StatesGroup):
    category1 = State()
    expenses1 = State()
    category2 = State()
    expenses2 = State()
    category3 = State()
    expenses3 = State()


@router.message(F.text == "Личные финансы")
async def start_finances(message: Message, state: FSMContext, db: Database):
    if not await db.fetch_user(message.from_user.id):
        await message.answer("Вы ещё не зарегистрированы. Сначала выберите «Регистрация в телеграм боте».")
        return
    await state.set_state(FinancesForm.category1)
    await message.answer("Введите первую категорию расходов:")


@router.message(StateFilter(FinancesForm.category1))
async def set_category1(message: Message, state: FSMContext):
    await state.update_data(category1=message.text)
    await state.set_state(FinancesForm.expenses1)
    await message.answer("Введите сумму расходов для категории 1:")


@router.message(StateFilter(FinancesForm.expenses1))
async def set_expenses1(message: Message, state: FSMContext):
    amount = _parse_amount(message.text)
    if amount is None:
        await message.answer("Пожалуйста, введите число. Например: 1250.50")
        return
    await state.update_data(expenses1=amount)
    await state.set_state(FinancesForm.category2)
    await message.answer("Введите вторую категорию расходов:")


@router.message(StateFilter(FinancesForm.category2))
async def set_category2(message: Message, state: FSMContext):
    await state.update_data(category2=message.text)
    await state.set_state(FinancesForm.expenses2)
    await message.answer("Введите сумму расходов для категории 2:")


@router.message(StateFilter(FinancesForm.expenses2))
async def set_expenses2(message: Message, state: FSMContext):
    amount = _parse_amount(message.text)
    if amount is None:
        await message.answer("Пожалуйста, введите число. Например: 980")
        return
    await state.update_data(expenses2=amount)
    await state.set_state(FinancesForm.category3)
    await message.answer("Введите третью категорию расходов:")


@router.message(StateFilter(FinancesForm.category3))
async def set_category3(message: Message, state: FSMContext):
    await state.update_data(category3=message.text)
    await state.set_state(FinancesForm.expenses3)
    await message.answer("Введите сумму расходов для категории 3:")


@router.message(StateFilter(FinancesForm.expenses3))
async def finalize_finances(message: Message, state: FSMContext, db: Database):
    user_data = await state.get_data()
    amount = _parse_amount(message.text)
    if amount is None:
        await message.answer("Пожалуйста, введите число. Например: 430.75")
        return
    user_data["expenses3"] = amount
    user_data["telegram_id"] = message.from_user.id
    await db.update_finances(message.from_user.id, user_data)
    await state.clear()
    await message.answer("Категории и расходы сохранены!")


def _parse_amount(value: str) -> float | None:
    value = value.replace(",", ".")
    try:
        return float(value)
    except ValueError:
        return None

