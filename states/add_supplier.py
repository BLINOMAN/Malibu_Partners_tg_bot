from aiogram.fsm.state import State
from aiogram.fsm.state import StatesGroup


class AddSupplier(StatesGroup):

    name = State()

    city = State()

    phone = State()

    directions = State()

    duplicate_confirmation = State()

    finish = State()