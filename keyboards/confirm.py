from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def confirm_duplicate_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Всё равно добавить",
                    callback_data="confirm_duplicate"
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Отмена",
                    callback_data="cancel"
                )
            ]
        ]
    )