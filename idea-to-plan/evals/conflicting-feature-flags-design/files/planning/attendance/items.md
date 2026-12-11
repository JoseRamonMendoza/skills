| code | kind | cycle | title | detail | status | links |
|---|---|---|---|---|---|---|
| R1 | requirement | attendance | A player can answer for the next match | WHEN a player opens the match page, THE SYSTEM SHALL show yes / no / maybe and save the choice. | approved | |
| R2 | requirement | attendance | One answer per player | THE SYSTEM SHALL keep exactly one answer per logged-in player per match. IF a player answers twice, THEN THE SYSTEM SHALL replace the earlier answer. | approved | D1 |
| R3 | requirement | attendance | The coach sees who is coming | WHEN the coach opens the match page, THE SYSTEM SHALL list every player with their answer and the players who have not answered. | approved | |
| D1 | decision | attendance | How a player is identified | Decided: every answer is tied to a logged-in account (email magic link, session cookie). Chosen so answers cannot be faked or duplicated. | decided | |
| A1 | design | attendance | Accounts | Magic-link sign-in and sessions. Never stores passwords. | approved | R2 |
| A2 | design | attendance | Answers store | One row per (player account, match). | approved | R1, R2 |
| A3 | design | attendance | Match page | Shows the choice to players and the list to the coach. | approved | R1, R3 |
| T1 | task | attendance | Magic-link sign-in | Sign-in flow and session. | done | R2 |
| T2 | task | attendance | Save an answer | Answers store keyed by account and match. | done | R1, R2 |
| T3 | task | attendance | Coach list | List with missing players. | open | R3 |
