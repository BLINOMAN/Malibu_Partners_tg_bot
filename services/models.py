from dataclasses import dataclass


@dataclass
class Supplier:

    id: int
    name: str
    city: str

    phone: str | None = None
    status: str | None = None


@dataclass
class User:

    id: int | None
    role: str | None
    username: str | None