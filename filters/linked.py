from aiogram.filters import BaseFilter
from aiogram.types import Message

from services.api import APIClient
from services.exceptions import LinkPending


class LinkedFilter(BaseFilter):

    async def __call__(self, message: Message) -> bool:

        api = APIClient(message.from_user)

        try:
            me = await api.get_me()
        except LinkPending:
            return False

        return me.get("role") is not None