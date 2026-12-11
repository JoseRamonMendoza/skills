# Requirements: reminders (approved)

Scope in: a reminder text the coach can copy. Out: sending messages automatically.

R1  The coach gets a reminder text for players who have not answered
Why: the coach wants to nudge only the people who are missing.
R1.1  WHEN the coach asks for a reminder, THE SYSTEM SHALL return a text that names every player who has not answered the next match.
      Check: test, tests/test_reminder.py: three players, one unanswered; assert the text contains that name and not the other two.
R1.2  IF every player has answered, THEN THE SYSTEM SHALL return the text "Everyone has answered."
      Check: test, tests/test_reminder.py: all answered; assert the exact text.
R1.3  WHEN the coach pastes the text into WhatsApp, THE SYSTEM SHALL have produced it without line breaks inside a name.
      Check: manual, coach, on a phone: paste the text for a squad with a two-word name ("De Bruyne"); the name is on one line.

R2  The reminder respects the answer deadline
Why: after the deadline nobody should be nudged.
R2.1  WHILE the deadline has not passed, THE SYSTEM SHALL include the deadline time in the text.
      Check: test, tests/test_reminder.py: deadline in the future; assert the text contains the formatted time.
R2.2  IF the deadline has passed, THEN THE SYSTEM SHALL tell the coach that answers are closed.
