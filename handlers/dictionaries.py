from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from services.api import APIClient

router = Router()


@router.message(Command("cities"))
@router.message(F.text == "🏙 Города")
async def cities(message: Message):
    api = APIClient(message.from_user)

    cities = await api.get_cities()

    text = "\n".join(
        f"• {city['name'] if isinstance(city, dict) else city}"
        for city in cities
    )

    await message.answer(text or "Список пуст.")


@router.message(Command("directions"))
@router.message(F.text == "🛠 Направления")
async def directions(message: Message):
    api = APIClient(message.from_user)

    directions = await api.get_work_directions()

    text = "\n".join(
        f"{d['id']}. {d['name']}"
        for d in directions
    )

    await message.answer(text or "Список пуст.")