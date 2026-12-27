from app.events.bus import EventBus
from app.models.ticket import Ticket
from app.repositories.ticket_repo import TicketRepository
from app.services.notifier import Notifier

class TicketService:
    def __init__(self, repo: TicketRepository, bus: EventBus, notifier: Notifier) -> None:
        self.repo = repo
        self.bus = bus
        self.notifier = notifier

    def create_ticket(self, title: str, description: str, priority: str, requester_id: int) -> int:
        if not title.strip() or not description.strip():
            raise ValueError("Title and description are required.")
        ticket_id = self.repo.create_ticket(title.strip(), description.strip(), priority, requester_id)
        self.bus.publish("ticket.created", {"ticket_id": ticket_id, "title": title.strip()})
        return ticket_id

    def change_status(self, ticket_id: int, new_status: str, actor_id: int | None = None) -> None:
        row = self.repo.get_by_id(ticket_id)
        if not row:
            raise LookupError("Ticket not found.")

        ticket = Ticket(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            priority=row["priority"],
            status=row["status"],
            requester_id=row["requester_id"],
            technician_id=row["technician_id"],
        )

        if not ticket.can_transition_to(new_status):
            raise ValueError(f"Cannot transition from {ticket.status} to {new_status}.")

        old_status = ticket.status
        self.repo.update_status(ticket_id, old_status, new_status, actor_id)
        self.bus.publish(
            "ticket.status_changed",
            {"ticket_id": ticket_id, "old_status": old_status, "new_status": new_status},
        )