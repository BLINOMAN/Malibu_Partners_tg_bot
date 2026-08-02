import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.redis import RedisStorage
from redis.asyncio import Redis

from config import settings

from handlers import routers

from middlewares import (
    APIMiddleware,
    ErrorMiddleware,
    LoggingMiddleware,
)

from services import (
    create_session,
    close_session,
)


def setup_logging() -> None:
    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO),
        format=(
            "%(asctime)s | "
            "%(levelname)-8s | "
            "%(name)s | "
            "%(message)s"
        ),
    )


async def on_startup(bot: Bot) -> None:
    logging.info("Creating HTTP session...")
    await create_session()

    logging.info("Deleting webhook...")
    await bot.delete_webhook(drop_pending_updates=True)

    me = await bot.get_me()

    logging.info(
        "Bot started: @%s (%s)",
        me.username,
        me.id,
    )


async def on_shutdown(
    bot: Bot,
    redis: Redis,
) -> None:

    logging.info("Closing HTTP session...")
    await close_session()

    logging.info("Closing Redis...")
    await redis.close()

    logging.info("Closing Telegram session...")
    await bot.session.close()


async def main():

    setup_logging()

    redis = Redis.from_url(
        settings.redis_url,
        encoding="utf-8",
        decode_responses=True,
    )

    storage = RedisStorage(redis)

    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(
            parse_mode=ParseMode.HTML,
        ),
    )

    dp = Dispatcher(
        storage=storage,
    )

    # ---------------- Middleware ----------------

    dp.message.middleware(LoggingMiddleware())
    dp.callback_query.middleware(LoggingMiddleware())

    dp.message.middleware(APIMiddleware())
    dp.callback_query.middleware(APIMiddleware())

    dp.message.middleware(ErrorMiddleware())
    dp.callback_query.middleware(ErrorMiddleware())

    # ---------------- Routers ----------------

    for router in routers:
        dp.include_router(router)

    await on_startup(bot)

    try:
        await dp.start_polling(
            bot,
            allowed_updates=dp.resolve_used_update_types(),
        )

    finally:
        await on_shutdown(
            bot,
            redis,
        )


if __name__ == "__main__":
    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        logging.info("Bot stopped.")

    except Exception:
        logging.exception("Fatal error")