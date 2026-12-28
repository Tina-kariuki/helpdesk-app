\# IT Helpdesk MVP



A lightweight Python/Flask IT Helpdesk REST API built with clean layering, priority-based ticket triage, an internal event bus, and HMAC-SHA256 signed audit notifications.



\## Features



\- \*\*Layered Architecture:\*\* Separates routes (`app/routes/tickets.py`), business logic (`app/services/ticket\_service.py`), repositories (`app/repositories/ticket\_repo.py`), and domain models (`app/models/`).

\- \*\*Priority Triage Queue:\*\* Uses Python's `heapq` (`app/services/triage.py`) to prioritize tickets cleanly.

\- \*\*Event-Driven Notifications:\*\* Publishes `ticket.created` and `ticket.status\_changed` events through an in-memory `EventBus` (`app/events/bus.py`) to a `ConsoleNotifier` (`app/services/notifier.py`).

\- \*\*HMAC-SHA256 Payload Signing:\*\* Signs status-change audit messages using `AUDIT\_SIGNING\_SECRET` (`app/services/signing.py`) loaded via `python-dotenv`.

\- \*\*Environment Security:\*\* `.env`, `venv/`, and local database/cache files are excluded via `.gitignore`.



\## Project Structure



```text

helpdesk\_app/

├── app/

│   ├── config.py

│   ├── db.py

│   ├── events/bus.py

│   ├── models/

│   ├── repositories/ticket\_repo.py

│   ├── routes/tickets.py

│   └── services/

│       ├── notifier.py

│       ├── signing.py

│       ├── ticket\_service.py

│       └── triage.py

├── templates/index.html

├── requirements.txt

└── run.py

