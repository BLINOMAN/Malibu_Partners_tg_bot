import logging
from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message


logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Any, dict], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: dict,
    ) -> Any:

        user = getattr(event, "from_user", None)

        handler_name = getattr(
            handler,
            "__name__",
            handler.__class__.__name__,
        )

        logger.info(
            "User=%s (%s) Handler=%s",
            user.id if user else "-",
            user.username if user else "-",
            handler_name,
        )

        return await handler(event, data)