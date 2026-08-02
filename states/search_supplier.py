from aiogram.fsm.state import State, StatesGroup


class SearchSupplier(StatesGroup):
    query = State()
