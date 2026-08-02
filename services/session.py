from aiohttp import ClientSession

_session: ClientSession | None = None


async def create_session() -> None:
    global _session

    if _session is None or _session.closed:
        _session = ClientSession()


async def close_session() -> None:
    global _session

    if _session and not _session.closed:
        await _session.close()


def get_session() -> ClientSession:
    if _session is None:
        raise RuntimeError("HTTP session is not initialized.")

    return _session