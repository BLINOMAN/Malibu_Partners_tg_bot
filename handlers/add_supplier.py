from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from keyboards.confirm import confirm_duplicate_keyboard
from services.api import APIClient
from services.exceptions import DuplicateSupplier
from states import AddSupplier

router = Router()


@router.message(Command("add"))
@router.message(F.text == "➕ Добавить")
async def add_supplier(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(AddSupplier.name)
    await message.answer(
        "Введите название поставщика.\n\n"
        "Для отмены отправьте /cancel."
    )


@router.message(Command("cancel"))
async def cancel_addition(message: Message, state: FSMContext):
    if await state.get_state() is None:
        await message.answer("Нет активного добавления.")
        return

    await state.clear()
    await message.answer("Добавление поставщика отменено.")


@router.message(AddSupplier.name)
async def set_name(message: Message, state: FSMContext):
    name = (message.text or "").strip()
    if not name:
        await message.answer("Название не может быть пустым.")
        return

    await state.update_data(name=name)
    await state.set_state(AddSupplier.city)
    await message.answer("Введите город.")


@router.message(AddSupplier.city)
async def set_city(message: Message, state: FSMContext):
    city = (message.text or "").strip()
    if not city:
        await message.answer("Город не может быть пустым.")
        return

    await state.update_data(city=city)
    await state.set_state(AddSupplier.phone)
    await message.answer("Введите телефон поставщика.")


@router.message(AddSupplier.phone)
async def set_phone(message: Message, state: FSMContext):
    phone = (message.text or "").strip()
    if not phone:
        await message.answer("Телефон не может быть пустым.")
        return

    api = APIClient(message.from_user)
    directions = await api.get_work_directions()

    if not directions:
        await state.clear()
        await message.answer(
            "❌ В системе пока нет направлений работы.\n"
            "Сначала добавьте их в панели администратора, "
            "затем начните добавление поставщика заново."
        )
        return

    await state.update_data(phone=phone)
    await state.set_state(AddSupplier.directions)

    directions_text = "\n".join(
        f"{direction['id']}. {direction['name']}"
        for direction in directions
    )

    await message.answer(
        "Доступные направления:\n"
        f"{directions_text}\n\n"
        "Введите нужные ID через запятую."
    )


@router.message(AddSupplier.directions)
async def set_directions(message: Message, state: FSMContext):
    raw_directions = (message.text or "").strip()

    try:
        direction_ids = [
            int(item.strip())
            for item in raw_directions.split(",")
            if item.strip()
        ]
    except ValueError:
        await message.answer(
            "ID направлений должны быть числами через запятую."
        )
        return

    if not direction_ids or any(item <= 0 for item in direction_ids):
        await message.answer("Укажите хотя бы один положительный ID.")
        return

    api = APIClient(message.from_user)
    directions = await api.get_work_directions()
    available_ids = {
        direction["id"]
        for direction in directions
    }
    unknown_ids = [
        direction_id
        for direction_id in direction_ids
        if direction_id not in available_ids
    ]

    if unknown_ids:
        await message.answer(
            "Неизвестные ID направлений: "
            + ", ".join(map(str, unknown_ids))
        )
        return

    await state.update_data(work_direction_ids=direction_ids)

    data = await state.get_data()

    try:
        supplier = await api.create_supplier(data)
    except DuplicateSupplier as exc:
        await state.set_state(AddSupplier.duplicate_confirmation)
        await message.answer(
            "⚠️ Найдены возможные дубли.\n\n"
            f"Количество совпадений: {len(exc.matches)}\n"
            "Добавить поставщика всё равно?",
            reply_markup=confirm_duplicate_keyboard(),
        )
        return

    await state.clear()
    await message.answer(
        "✅ Поставщик добавлен.\n"
        f"ID: {supplier.get('id', '—')}\n"
        f"Название: {supplier.get('name', data['name'])}"
    )


@router.callback_query(
    AddSupplier.duplicate_confirmation,
    F.data == "confirm_duplicate",
)
async def confirm_duplicate(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = await state.get_data()
    api = APIClient(callback.from_user)
    supplier = await api.create_supplier_confirm(data)

    await state.clear()
    await callback.answer()

    if callback.message:
        await callback.message.edit_reply_markup(reply_markup=None)
        await callback.message.answer(
            "✅ Поставщик добавлен.\n"
            f"ID: {supplier.get('id', '—')}\n"
            f"Название: {supplier.get('name', data['name'])}"
        )


@router.callback_query(
    AddSupplier.duplicate_confirmation,
    F.data == "cancel",
)
async def cancel_duplicate(
    callback: CallbackQuery,
    state: FSMContext,
):
    await state.clear()
    await callback.answer("Добавление отменено.")

    if callback.message:
        await callback.message.edit_reply_markup(reply_markup=None)
        await callback.message.answer("Добавление поставщика отменено.")