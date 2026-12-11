# Decisions

- D1 (owner, 2026-08-03): A reservation never leaves stock negative.
- D2 (owner, 2026-08-19): Reservations are persisted by `inv/db.py`; nothing else talks to the database.
