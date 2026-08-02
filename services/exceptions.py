class APIError(Exception):
    pass


class LinkPending(APIError):
    """Telegram ещё не привязан."""


class DuplicateSupplier(APIError):
    def __init__(self, matches):
        self.matches = matches


class Unauthorized(APIError):
    pass


class Forbidden(APIError):
    pass


class NotFound(APIError):
    pass