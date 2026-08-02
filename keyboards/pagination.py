from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def pagination_keyboard(
    page: int,
    has_next: bool
) -> InlineKeyboardMarkup:

    buttons = []

    row = []

    if page > 0:
        row.append(
            InlineKeyboardButton(
                text="⬅️",
                callback_data=f"page:{page-1}"
            )
        )

    row.append(
        InlineKeyboardButton(
            text=f"{page+1}",
            callback_data="ignore"
        )
    )

    if has_next:
        row.append(
            InlineKeyboardButton(
                text="➡️",
                callback_data=f"page:{page+1}"
            )
        )

    buttons.append(row)

    return InlineKeyboardMarkup(
        inline_keyboard=buttons
    )