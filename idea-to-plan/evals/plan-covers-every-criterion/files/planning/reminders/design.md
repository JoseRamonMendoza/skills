# Design: reminders (approved)

## Parts and boundaries
- Reminder text (A1): pure function build_reminder(players, answers, deadline, now) -> str in src/reminder.py; no I/O.
- Coach page hook (A2): calls build_reminder and shows a copy button; depends on A1; src/coach_page.py.

## Requirement coverage
R1 -> A1, A2;  R2 -> A1
