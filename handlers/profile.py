from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from services.api import APIClient

router = Router()


@router.message(Command("me"))
@router.message(F.text == "👤 Профиль")
async def me(message: Message):
    api = APIClient(message.from_user)

    user = await api.get_me()

    text = (
        "👤 Ваш профиль\n\n"
        f"ID: {user.get('id')}\n"
        f"Роль: {user.get('role')}\n"
        f"Username: @{message.from_user.username}"
    )

    await message.answer(text)