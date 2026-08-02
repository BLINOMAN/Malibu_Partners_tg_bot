from typing import Callable, Awaitable, Dict, Any

from aiogram import BaseMiddleware

from services.api import APIClient


class APIMiddleware(BaseMiddleware):

    async def __call__(
        self,
        handler: Callable,
        event,
        data: Dict[str, Any],
    ):

        telegram_user = data.get("event_from_user")

        if telegram_user:
            data["api"] = APIClient(telegram_user)

        return await handler(event, data)