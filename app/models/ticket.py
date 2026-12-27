from dataclasses import dataclass
from typing import Optional

ALLOWED_TRANSITIONS = {
    "open": {"in_progress", "closed"},
    "in_progress": {"resolved", "open"},
    "resolved": {"closed", "in_progress"},
    "closed": set(),
}

@dataclass
class Ticket:
    id: Optional[int]
    title: str
    description: str
    priority: str
    status: str
    requester_id: int
    technician_id: Optional[int] = None

    def can_transition_to(self, new_status: str) -> bool:
        return new_status in ALLOWED_TRANSITIONS.get(self.status, set())