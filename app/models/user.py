from dataclasses import dataclass

@dataclass
class User:
    id: int
    full_name: str
    email: str
    role: str

    def can_resolve_tickets(self) -> bool:
        return False

class Requester(User):
    pass

class Technician(User):
    def can_resolve_tickets(self) -> bool:
        return True