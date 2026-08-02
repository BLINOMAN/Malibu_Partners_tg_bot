from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def supplier_keyboard(supplier_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📄 Открыть",
                    callback_data=f"supplier:{supplier_id}"
                )
            ]
        ]
    )