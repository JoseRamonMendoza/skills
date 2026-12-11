# Change loop

Use this when a project already has a tracker and something new arrives: a feature, a task, a changed mind, a
bug whose fix touches the design, or a finding from the build that contradicts the plan.

The point is to answer one question honestly before any task is added: **does this fit the design we approved,
or does the design have to change?** New work added without that check is how a coherent design decays.

## 1. Open the change

Create a change row (`C1`, `C2`, …) on the tracker with the request in the owner's words and status `open`. If
the owner filed it on the tracker page it already exists with status `requested`: take that row over.

Run intake on it (type and size, as in `SKILL.md`). A hotfix needs no change loop.

## 2. Its own discovery and requirements

The new request gets the same care as the first one, scaled to its size: read the code and the current
requirements and design, find the why, list assumptions, ask what only the owner can answer. Then write its
requirements as a **delta** against the approved ones, in three groups:

```
## Added
R14  Players can gift a decal to a friend
- WHEN a player sends a decal they own, THE SYSTEM SHALL move it to the friend's inventory within one sync.
- IF the friend's inventory is full, THEN THE SYSTEM SHALL refuse the gift and keep the decal with the sender.

## Modified
R3  Decals survive reinstall                      (was: ownership is permanent)
- full new text of the requirement, with every criterion, not only the changed line

## Removed
R7  Decals are bound to the device               reason: contradicts R14
```

- A **Modified** entry carries the whole new requirement. A partial one loses the unchanged criteria when it is
  merged.
- **Added** is for something new that changes no existing behaviour. If existing behaviour changes, it is
  Modified.
- **Removed** always states the reason.

## 3. Impact check

Walk the tracker's links from the delta outward: each modified or removed requirement → the design rows that
serve it → the tasks that serve it → the decisions those rested on. Also check each added requirement against
every decision and every "never touches" boundary in the design. Then classify:

| Result | Meaning | What happens |
|---|---|---|
| **Fits** | The current parts, interfaces and data already carry it. | New tasks only. |
| **Extends** | It needs a new part or a new interface, and nothing existing changes. | The design gains rows; new tasks. |
| **Conflicts** | It contradicts a decision, breaks an interface, changes stored data, or makes an approved requirement false. | The design must change before anything is planned. |

Say which it is and show the evidence: the rows it touches and why. If you are unsure between two, treat it as
the heavier one; a conflict mistaken for a fit is the failure this loop exists to prevent.

Also state the cost in work already done: which finished tasks would need redoing.

## 4. Present it

One message to the owner:

- the request as you understood it, and its why
- the delta
- the impact: fits, extends or conflicts, with the affected rows by code
- for a conflict: the options (change the design; reshape the request so it fits; do not do it), what each costs,
  and your recommendation
- what you need from them

On the tracker, at the same time: set every affected requirement, design row, task and decision to `review`, and
note the change code on each. The owner should be able to open the page and see exactly what this request puts
in question, before deciding.

A row is affected only if you can say in one sentence what in it would become false or would have to be redone.
Write that sentence for each marked row in the change row's detail. Rows that stay true but should wait for the
decision (a task that builds on a part in question, a part that only uses a changed interface) are not marked:
list them in the change row as "on hold" with the reason. A review list is useful because it is short; marking
everything nearby tells the owner nothing about where the real conflict is.

## 5. On approval, merge

Only after the owner approves:

1. **Requirements:** add the Added rows; replace Modified rows with the new text; mark Removed rows superseded
   (never delete them). Each carries the change code.
2. **Design** (extends or conflicts): rewrite the design document to describe the new shape. Add or update design
   rows. For every decision that no longer holds, mark it superseded and create the new decision, linked both
   ways. The old decision's text is not edited.
3. **Plan:** add the new tasks, linked to the requirements they serve. Tasks that no longer apply are marked
   superseded; finished tasks that must be redone get a new task that says what to undo.
4. Clear `review` from every row that was confirmed unchanged.
5. Set the change row to `merged` with a one-line outcome.

A conflict that changes the design goes through Gate 2 again for the changed parts, and new tasks go through
Gate 3. A fit needs only the owner's approval of the delta and the tasks, which can be one message.

If the owner rejects the request, set the change to `rejected` with their reason and clear every `review` mark.
The record of a rejected idea is useful the next time it comes up.

## Findings from the build

When implementation shows the design or a requirement is wrong, that is a change like any other, with you as
the requester. Stop the affected task, open the change with what you found and the evidence, run the impact
check, and bring it to the owner. Do not build something other than the approved plan and explain afterwards.
