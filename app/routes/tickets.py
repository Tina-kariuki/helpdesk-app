from flask import Blueprint, jsonify, request, render_template
from app.events.bus import EventBus
from app.repositories.ticket_repo import TicketRepository
from app.services.notifier import ConsoleNotifier
from app.services.signing import sign_payload
from app.services.ticket_service import TicketService
from app.services.triage import triage_tickets

bp = Blueprint("tickets", __name__)

bus = EventBus()
notifier = ConsoleNotifier()
repo = TicketRepository()
service = TicketService(repo=repo, bus=bus, notifier=notifier)


def _handle_status_changed(payload: dict) -> None:
    try:
        sig = sign_payload(payload)
        sig_note = f" [sig={sig[:12]}...]"
    except ValueError:
        sig_note = " [sig=UNSIGNED]"

    notifier.send(
        "helpdesk-team",
        f"Ticket #{payload['ticket_id']} moved {payload['old_status']} -> {payload['new_status']}{sig_note}",
    )


bus.subscribe("ticket.status_changed", _handle_status_changed)


@bp.get("/")
def home():
    return render_template("index.html")


@bp.get("/api/tickets")
def list_tickets():
    return jsonify(repo.list_tickets())


@bp.get("/api/tickets/triage")
def get_triage_queue():
    return jsonify(triage_tickets(repo.list_tickets()))


@bp.post("/api/tickets")
def create_ticket():
    data = request.get_json(force=True)
    try:
        ticket_id = service.create_ticket(
            title=data.get("title", ""),
            description=data.get("description", ""),
            priority=data.get("priority", "medium"),
            requester_id=int(data.get("requester_id", 1)),
        )
        return jsonify({"id": ticket_id, "status": "open"}), 201
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@bp.patch("/api/tickets/<int:ticket_id>/status")
def update_status(ticket_id: int):
    data = request.get_json(force=True)
    try:
        service.change_status(
            ticket_id=ticket_id,
            new_status=data.get("status", ""),
            actor_id=data.get("actor_id"),
        )
        return jsonify({"id": ticket_id, "status": data.get("status")})
    except LookupError as exc:
        return jsonify({"error": str(exc)}), 404
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400