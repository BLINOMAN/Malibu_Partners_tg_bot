from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🔍 Поиск"),
                KeyboardButton(text="➕ Добавить"),
            ],
            [
                KeyboardButton(text="🏙 Города"),
                KeyboardButton(text="🛠 Направления"),
            ],
            [
                KeyboardButton(text="👤 Профиль"),
            ],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите действие"
    )