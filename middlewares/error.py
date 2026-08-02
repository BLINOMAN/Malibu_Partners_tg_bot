import logging

from typing import Callable, Awaitable, Dict, Any

from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery

from services.exceptions import (
    APIError,
    DuplicateSupplier,
    Forbidden,
    LinkPending,
    NotFound,
    Unauthorized,
)

logger = logging.getLogger(__name__)


class ErrorMiddleware(BaseMiddleware):

    async def __call__(
        self,
        handler: Callable,
        event,
        data: Dict[str, Any],
    ):

        try:
            return await handler(event, data)

        except LinkPending:

            text = (
                "⏳ Ваш Telegram ещё не привязан.\n"
                "Выполните /start."
            )

        except Unauthorized:

            text = (
                "❌ Ошибка авторизации."
            )

        except Forbidden:

            text = (
                "🚫 Недостаточно прав."
            )

        except NotFound:

            text = (
                "Ничего не найдено."
            )

        except DuplicateSupplier as exc:

            text = (
                "⚠ Найдены возможные дубли.\n\n"
                f"Количество совпадений: {len(exc.matches)}"
            )

        except APIError as exc:

            logger.exception(exc)

            text = (
                "Ошибка сервера."
            )

        except Exception:

            logger.exception("Unhandled exception")

            text = (
                "Произошла непредвиденная ошибка."
            )

        if isinstance(event, Message):
            await event.answer(text)

        elif isinstance(event, CallbackQuery):
            await event.answer(text, show_alert=True)