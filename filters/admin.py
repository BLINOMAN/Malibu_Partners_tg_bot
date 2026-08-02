from aiogram.filters import BaseFilter
from aiogram.types import Message

from services.api import APIClient


class AdminFilter(BaseFilter):

    async def __call__(self, message: Message) -> bool:

        api = APIClient(message.from_user)

        me = await api.get_me()

        return me.get("role") == "admin"