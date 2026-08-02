from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from services.api import APIClient
from states import SearchSupplier

router = Router()


@router.message(F.text == "🔍 Поиск")
async def search_prompt(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(SearchSupplier.query)
    await message.answer(
        "Введите название поставщика для поиска.\n\n"
        "Для отмены отправьте /cancel."
    )


@router.message(Command("search"))
async def search(message: Message, state: FSMContext):
    query = (message.text or "").replace("/search", "", 1).strip()

    if not query:
        await state.set_state(SearchSupplier.query)
        await message.answer("Введите название поставщика.")
        return

    await state.clear()
    await send_search_results(message, query)


@router.message(SearchSupplier.query, Command("cancel"))
async def cancel_search(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Поиск отменён.")


@router.message(SearchSupplier.query)
async def search_by_button(message: Message, state: FSMContext):
    query = (message.text or "").strip()

    if not query:
        await message.answer("Название не может быть пустым.")
        return

    await state.clear()
    await send_search_results(message, query)


async def send_search_results(message: Message, query: str):
    api = APIClient(message.from_user)

    result = await api.search_suppliers(query)

    items = result.get("items", []) if isinstance(result, dict) else result

    if not items:
        await message.answer("Ничего не найдено.")
        return

    for supplier in items:
        text = (
            f"🏢 {supplier['name']}\n"
            f"🏙 {supplier['city']}\n"
            f"📞 {supplier.get('phone', '-')}"
        )

        await message.answer(text)