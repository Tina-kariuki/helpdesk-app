from email.utils import parsedate_to_datetime
import heapq
from datetime import datetime, timezone

PRIORITY_RANK = {
    "high": 0,
    "medium": 1,
    "low": 2,
}


def _to_timestamp(created_at) -> float:
    if isinstance(created_at, datetime):
        dt = created_at if created_at.tzinfo else created_at.replace(tzinfo=timezone.utc)
        return dt.timestamp()

    if isinstance(created_at, str) and created_at.strip():
        raw = created_at.strip()
        dt = None
        try:
            dt = datetime.fromisoformat(raw)
        except ValueError:
            try:
                dt = parsedate_to_datetime(raw)
            except (TypeError, ValueError):
                dt = None

        if dt is not None:
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.timestamp()

    return 0.0


def triage_tickets(tickets: list[dict]) -> list[dict]:
    heap = []
    for idx, ticket in enumerate(tickets):
        status = str(ticket.get("status", "")).lower()
        if status in ("resolved", "closed"):
            continue
        rank = PRIORITY_RANK.get(str(ticket.get("priority", "medium")).lower(), 9)
        age_key = _to_timestamp(ticket.get("created_at"))
        heapq.heappush(heap, (rank, age_key, idx, ticket))

    ordered = []
    while heap:
        _, _, _, ticket = heapq.heappop(heap)
        ordered.append(ticket)
    return ordered