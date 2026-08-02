from aiogram.filters.callback_data import CallbackData


class SupplierCallback(CallbackData, prefix="supplier"):
    id: int


class PageCallback(CallbackData, prefix="page"):
    page: int


class ConfirmDuplicateCallback(
    CallbackData,
    prefix="duplicate"
):
    confirm: bool