from __future__ import annotations

from aiogram import Router

from .exchange import router as exchange_router
from .finances import router as finances_router
from .registration import router as registration_router
from .tips import router as tips_router


def setup_routers() -> Router:
    root_router = Router()
    root_router.include_router(registration_router)
    root_router.include_router(exchange_router)
    root_router.include_router(tips_router)
    root_router.include_router(finances_router)
    return root_router

