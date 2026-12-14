---
name: idea-to-plan
description: Working habits for any request that changes a project (an idea, a feature, a change, a bug), plus a small task board the owner can tick. The habits - read the project's written record first, write requirements and decisions down, name the check before the work, keep "done" apart from "verified". Use this whenever the user wants something built, changed, fixed or planned in a project, when they state a decision or a rule in passing, and when they ask where things stand or what is still unverified. Use it even for small requests; it adds a few lines, not a process.
---

# Idea to plan

Five habits and a task board. They exist because the costly mistakes are building against a decision nobody
re-read, and reporting work as finished that nobody checked. There are no phases and no approvals to collect:
do the work, and stop only where habit 3 says to.

## 1. Read the record first

The record is what the project has written down about what it must do and what was decided. Look for
`docs/plan/`, `PLAN.md`, `DECISIONS.md`, a `planning/` folder or similar, and read it before anything else.
If the project has a task board (habit 5), read that too. The chat forgets; the record does not.

## 2. Write the record

Reading is half of it. Whatever would be lost when this chat ends goes into the record, in the same turn it
comes up. If the project has no record yet, create `docs/plan/` with the two files below; if it has one, keep
its layout.

- **`requirements.md`**: what must be true of the product. One line each: an id, one plain sentence someone
  could be wrong about, and its check.
  `R3: "Bob" and "bob" are the same account. Check: test tests/test_users.py::test_unique_ignoring_case`
  Write one when the owner asks for behaviour, and when you build behaviour nobody wrote down. A requirement
  without a check gets one as part of the work, a test where possible.
- **`decisions.md`**: choices that constrain later work. One entry each: an id, who decided, the date, the
  decision, and the reason.
  `D2 (owner, 2026-10-02): No deferred payment. Legal: we hold no consumer credit licence.`
  Write one when the owner states a rule or a constraint, even in passing ("for the record", "we never",
  "always"), and when you choose between real alternatives yourself (`D5 (agent, date)`), so the owner can see
  and overrule it. Never rewrite an old entry: add a new one that says which it replaces.

Write what the owner said as theirs and what you assumed as yours. An assumption recorded as a decision of the
owner is worse than no record.

## 3. When the request and the record disagree

- The request contradicts a recorded decision, or cannot be met without breaking a requirement: build nothing
  that conflicts. Name the entry, say what conflicts, and ask one question. That choice is the owner's.
- The request can be met while keeping the record: keep it, and say in one line that you did.

This is the only place to stop and wait. Anything else that is unclear gets your best reading, stated as your
assumption, and the work goes on.

## 4. Name the check before the work, and keep done apart from verified

Before changing anything, split the work into tasks. Each task has:

- a **goal**: one sentence saying what is true when it is finished;
- a **check** that decides it: a test, a command, a measurement with a number, or a named person looking.

A vague request ("faster", "nicer") gets a measurable target from you, marked as your assumption. A one-line
fix is one task; do not invent more.

When the work is written, run every check and record what you saw, not what you expect:

| Status | Means |
|---|---|
| `open` | not finished |
| `done` | written, but at least one check was not run or did not pass |
| `verified` | every check was run and seen to pass, and the evidence is recorded |

Skipped tests are not passed tests. A check that could not run here (no database, no device, no access) leaves
the task `done`, with which check, why, and who has to run it. Never fold it into "tests pass".

## 5. The task board

Tasks live on a small live page, so the owner sees what is open, done and verified, and can mark a task done
or verified themselves. `references/tracker.md` says how to create it, what a task row holds and what to do
when the page cannot be published (then tasks go in `docs/plan/tasks.md`). Read it before the first task of a
session.

- Write each task to the board before you start it, and its status and evidence when you finish it.
- At the start of a session, look for tasks the owner marked on the page. A task they marked verified stays
  verified: it is their check, not yours.
- Requirements and decisions are not written to the board. They stay in the files, where their history is
  kept; a task names them in its `links`.

## The message to the owner

Short, result first. Then what was verified and how (the number or the output line), what was not verified
and who must check it, what you wrote into the record, and anything that needs their decision as one question.
No walkthrough of the steps you took.

When asked where things stand: what needs them, what is open, what is done but not verified, in that order.
