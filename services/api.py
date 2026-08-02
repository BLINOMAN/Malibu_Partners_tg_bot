from typing import Any

from aiohttp import ClientError

from config import settings

from .exceptions import (
    APIError,
    DuplicateSupplier,
    Forbidden,
    LinkPending,
    NotFound,
    Unauthorized,
)
from .session import get_session


class APIClient:
    def __init__(self, telegram_user):
        self.telegram_user = telegram_user

        self.headers = {
            "Authorization": f"Bearer {settings.bot_service_token}",
            "X-Telegram-Id": str(telegram_user.id),
            "X-Telegram-Username": telegram_user.username or "",
        }

    async def _request(
        self,
        method: str,
        endpoint: str,
        *,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
    ) -> dict[str, Any]:

        session = get_session()

        url = f"{settings.api_url}{endpoint}"

        try:
            async with session.request(
                method=method,
                url=url,
                headers=self.headers,
                params=params,
                json=json,
            ) as response:

                if response.content_type == "application/json":
                    body = await response.json()
                else:
                    body = {}

                if response.status == 200:
                    return body

                if response.status == 201:
                    return body

                if response.status == 202:
                    return body

                if response.status == 204:
                    return {}

                if response.status == 401:
                    raise Unauthorized()

                if response.status == 403:

                    if body.get("code") == "telegram_link_pending":
                        raise LinkPending()

                    raise Forbidden()

                if response.status == 404:
                    raise NotFound()

                if response.status == 409:
                    raise DuplicateSupplier(
                        body.get("details", {}).get("matches", [])
                    )

                raise APIError(
                    body.get(
                        "message",
                        f"Unexpected status: {response.status}",
                    )
                )

        except ClientError as exc:
            raise APIError(f"Connection error: {exc}") from exc

    # ------------------------------------------------------------------
    # USERS
    # ------------------------------------------------------------------

    async def get_me(self):
        return await self._request(
            "GET",
            "/users/me",
        )

    async def request_link(self):
        return await self._request(
            "POST",
            "/users/telegram-link-request",
        )

    # ------------------------------------------------------------------
    # DICTIONARIES
    # ------------------------------------------------------------------

    async def get_cities(self):
        return await self._request(
            "GET",
            "/cities",
        )

    async def get_work_directions(self):
        return await self._request(
            "GET",
            "/work-directions",
        )

    # ------------------------------------------------------------------
    # SUPPLIERS
    # ------------------------------------------------------------------

    async def search_suppliers(
        self,
        query: str = "",
        city: str | None = None,
        limit: int = 20,
        offset: int = 0,
    ):
        params = {
            "q": query,
            "limit": limit,
            "offset": offset,
        }

        if city:
            params["city"] = city

        return await self._request(
            "GET",
            "/suppliers",
            params=params,
        )

    async def get_supplier(
        self,
        supplier_id: int,
    ):
        return await self._request(
            "GET",
            f"/suppliers/{supplier_id}",
        )

    async def check_duplicates(
        self,
        supplier: dict[str, Any],
    ):
        return await self._request(
            "POST",
            "/suppliers/check-duplicates",
            json=supplier,
        )

    async def create_supplier(
        self,
        supplier: dict[str, Any],
    ):
        return await self._request(
            "POST",
            "/suppliers",
            json=supplier,
        )

    async def create_supplier_confirm(
        self,
        supplier: dict[str, Any],
    ):
        payload = supplier.copy()
        payload["confirm_duplicate"] = True

        return await self._request(
            "POST",
            "/suppliers",
            json=payload,
        )