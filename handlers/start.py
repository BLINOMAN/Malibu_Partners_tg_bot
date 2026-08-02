from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from services.api import APIClient
from services.exceptions import NotFound
from keyboards.main import main_keyboard

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    api = APIClient(message.from_user)

    try:
        me = await api.get_me()

    except NotFound:
        await message.answer(
            "⏳ Ваш Telegram ещё не привязан к аккаунту.\n\n"
            "Отправляю заявку..."
        )

        await api.request_link()

        await message.answer(
            "✅ Заявка отправлена.\n"
            "После подтверждения администратором снова выполните /start."
        )
        return

    except Exception as e:
        await message.answer(
            f"❌ Не удалось подключиться к серверу. {e}"
        )
        print()
        return

    role = me.get("role")

    if role is None:
        await message.answer(
            "⏳ Ваш Telegram ещё не привязан к аккаунту.\n\n"
            "Отправляю заявку..."
        )

        await api.request_link()

        await message.answer(
            "✅ Заявка отправлена.\n"
            "После подтверждения администратором снова выполните /start."
        )

        return

    username = me.get("username") or message.from_user.full_name

    await message.answer(
        f"Добро пожаловать, {username}!",
        reply_markup=main_keyboard()
    )