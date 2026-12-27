from typing import List, Optional, Dict, Any
from app.db import get_connection

class TicketRepository:
    def list_tickets(self) -> List[Dict[str, Any]]:
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT t.*, u.full_name AS requester_name
                    FROM tickets t
                    JOIN users u ON u.id = t.requester_id
                    ORDER BY t.created_at DESC
                    """
                )
                return cur.fetchall()
        finally:
            conn.close()

    def get_by_id(self, ticket_id: int) -> Optional[Dict[str, Any]]:
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM tickets WHERE id = %s", (ticket_id,))
                return cur.fetchone()
        finally:
            conn.close()

    def create_ticket(self, title: str, description: str, priority: str, requester_id: int) -> int:
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO tickets (title, description, priority, status, requester_id)
                    VALUES (%s, %s, %s, 'open', %s)
                    """,
                    (title, description, priority, requester_id),
                )
                ticket_id = cur.lastrowid
                cur.execute(
                    """
                    INSERT INTO audit_logs (ticket_id, actor_id, event_name, old_status, new_status)
                    VALUES (%s, %s, 'ticket_created', NULL, 'open')
                    """,
                    (ticket_id, requester_id),
                )
            conn.commit()
            return ticket_id
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def update_status(self, ticket_id: int, old_status: str, new_status: str, actor_id: Optional[int]) -> None:
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE tickets SET status = %s WHERE id = %s",
                    (new_status, ticket_id),
                )
                cur.execute(
                    """
                    INSERT INTO audit_logs (ticket_id, actor_id, event_name, old_status, new_status)
                    VALUES (%s, %s, 'status_changed', %s, %s)
                    """,
                    (ticket_id, actor_id, old_status, new_status),
                )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()