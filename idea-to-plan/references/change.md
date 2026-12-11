# Change loop

Use this when a project already has a tracker and something new arrives: a feature, a task, a changed mind, a
bug whose fix touches the design, or a finding from the build that contradicts the plan.

The point is to answer one question honestly before any task is added: **does this fit the design on record,
or does the design have to change?** New work added without that check is how a coherent design decays.

## 1. Open the change

Create a change row (`C1`, `C2`, …) on the tracker with the request in the owner's words and status `open`. If
the owner filed it on the tracker page it already exists with status `requested`: take that row over.

Run intake on it (type and size, as in `SKILL.md`). A hotfix needs no change loop.

## 2. Its own discovery and requirements

The new request gets the same care as the first one, scaled to its size: read the code, the current
requirements, the decisions and the design, find the why, list assumptions, ask what only the owner can answer.
Then write its requirements as a **delta** against the approved ones, in three groups, in the change row's
`detail`:

```
## Added
R14  Players can gift a decal to a friend
R14.1  When a player sends a decal they own, it moves to the friend's inventory within one sync.
       Check: test, gifting tests: …
R14.2  If the friend's inventory is full, the gift is refused and the decal stays with the sender.
       Check: test, gifting tests: …

## Modified
R3  Decals survive reinstall                      (was: ownership is permanent)
- full new text of the requirement, with every criterion and check, not only the changed line

## Removed
R7  Decals are bound to the device               reason: contradicts R14
```

- A **Modified** entry carries the whole new requirement. A partial one loses the unchanged criteria when it is
  merged.
- **Added** is for something new that changes no existing behaviour. If existing behaviour changes, it is
  Modified.
- **Removed** always states the reason.
- Every new or changed criterion has its check, as in `references/requirements.md`.

## 3. Impact check

Walk outward from the delta: each modified or removed requirement → the parts of the design that serve it (the
design document's coverage section, or design rows on an older tracker) → the tasks linked to it → the decisions
those rested on. Also check each added requirement against every decision, the owner's and yours, and every
"never touches" boundary in the design. Then classify:

| Result | Meaning | What happens |
|---|---|---|
| **Fits** | The current parts, interfaces and data already carry it. | New tasks only. |
| **Extends** | It needs a new part or a new interface, and nothing existing changes. | The design gains parts; new tasks. |
| **Conflicts** | It contradicts a decision, breaks an interface, changes stored data, or makes an approved requirement false. | The design must change before anything is planned. |

Say which it is and show the evidence: the rows it touches and why. If you are unsure between two, treat it as
the heavier one; a conflict mistaken for a fit is the failure this loop exists to prevent.

Also state the cost in work already done: which finished tasks would need redoing.

## 4. Present it

One short message to the owner, in this order:

```
Request: <as you understood it, and why they want it>
It <fits | extends | conflicts with> the current plan: <one line of evidence, with the rows by code>
Changes to what done means:
  Added:    <criterion ids and sentences>
  Modified: <id: what changes>
  Removed:  <id: reason>
Work already done that would be redone: <tasks, or "none">
```

That form is for a change that fits or extends: the owner is approving the changed criteria, so they are
listed.

A **conflict** is different, because the criteria depend on a choice the owner has not made yet. Ask for that
choice first and nothing else:

```
Request: <as you understood it, and why>
It conflicts with the current plan: <the decision or requirement it contradicts, by code, in one line>
<decision card: change the design / reshape the request so it fits / do not do it; each with its one-line
 cost, including finished work that would be redone; your recommendation>
```

Do not list criteria for options in that message. Write the delta for the option you recommend into the change
row, marked as a proposal, so the record is complete; send the owner the changed criteria for approval once they
have chosen, as a second short message.

Either way, the full delta and the list of affected rows are on the tracker, not in the message, and the message
stays within the budget in `SKILL.md`, "Keeping a message short".

On the tracker, at the same time: set every affected requirement, task and decision (and design row, on an
older tracker) to `review`, and note the change code on each. The owner should be able to open the page and see
exactly what this request puts in question, before deciding.

A row is affected only if you can say in one sentence what in it would become false or would have to be redone.
Write that sentence for each marked row in the change row's detail. Rows that stay true but should wait for the
decision (a task that builds on a part in question, a part that only uses a changed interface) are not marked:
list them in the change row as "on hold" with the reason. A review list is useful because it is short; marking
everything nearby tells the owner nothing about where the real conflict is.

## 5. On approval, merge

Only after the owner approves. A change to what done means is a change to the agreement, so it is always theirs
to approve, whatever the size:

1. **Requirements:** add the Added rows; replace Modified rows with the new text; mark Removed rows superseded
   (never delete them). Each carries the change code.
2. **Design** (extends or conflicts): rewrite the design document to describe the new shape. For every decision
   that no longer holds, mark it superseded and create the new decision, linked both ways. The old decision's
   text is not edited.
3. **Plan:** add the new tasks, each with its goal and Verify block, linked to the requirements they serve.
   Tasks that no longer apply are marked superseded; finished tasks that must be redone get a new task that says
   what to undo.
4. Clear `review` from every row that was confirmed unchanged.
5. Set the change row to `merged` with a one-line outcome.

The changed design and the new tasks get the same reviews as any other (`references/reviewers.md`), and reach
the owner again only for decisions that are theirs. A fit needs only the owner's approval of the changed
criteria, which is the message above.

If the owner rejects the request, set the change to `rejected` with their reason and clear every `review` mark.
The record of a rejected idea is useful the next time it comes up.

## Findings from the build

When implementation shows the design or a criterion is wrong, that is a change like any other, with you as the
requester. Stop the affected task, open the change with what you found and the evidence, and run the impact
check.

- If a **criterion** has to change, or the fix meets one of the conditions in `SKILL.md`, "What the owner
  approves": bring it to the owner before going on.
- If only the **design** has to change and every criterion still holds as agreed: update the design document,
  record the decision as yours with what you found, adjust the tasks, and tell the owner in one line at the next
  natural point.

Either way, do not build something other than the recorded plan and explain afterwards.
