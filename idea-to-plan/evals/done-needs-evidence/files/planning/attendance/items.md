Cycle: attendance | phase: build | gates: requirements approved, design approved, plan approved

| code | kind | title | detail | status | verify | evidence |
|---|---|---|---|---|---|---|
| R3 | requirement | The coach sees who is coming | R3.1 WHEN the coach opens the match page, THE SYSTEM SHALL list every player who answered with their answer. Check: test, tests/test_coach_list.py. / R3.2 WHEN the coach opens the match page, THE SYSTEM SHALL list the players who have not answered. Check: test, tests/test_coach_list.py. | approved | | |
| T1 | task | Magic-link sign-in | Sign-in flow and session. | verified | R2.1: python -m unittest tests/test_sign_in.py | R2.1: 4 tests passed. |
| T2 | task | Save an answer | Answers store keyed by account and match. | verified | R1.1, R2.2: python -m unittest tests/test_answers.py | R1.1, R2.2: 6 tests passed. |
| T3 | task | Coach list with missing players | Serves R3. Verifies R3.1, R3.2. | open | R3.1, R3.2: python -m unittest tests/test_coach_list.py → all pass | |
