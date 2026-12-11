# Design

The design says how the agreed criteria will be met: which parts exist, what each is responsible for, and how
they talk to each other. It should be short. A design for code nobody has touched yet is a hypothesis, so write
what is needed to plan from and expect the build to correct it.

The design is yours to write and decide. Its readers are the planner, the builder and the next session, not the
owner. The owner is brought in only for the decisions that are theirs (`SKILL.md`, "What the owner approves"),
each as a decision card. They are never asked to read the document in order to find those decisions.

## Two kinds of record

Keep them separate, because they answer different questions:

- **The design document** is the current shape of the system: what exists and how it fits together. When the
  shape changes, the document is rewritten to describe the new shape. It never accumulates history.
- **Decisions** are how it got there: one row per choice that someone might later ask "why" about. A decision is
  never edited into a different decision. When it stops being true it is marked superseded and linked to the one
  that replaced it.

A choice deserves its own decision row when it adds or removes a technology or dependency, changes an interface
other parts or tools rely on, or contradicts a rule the project had. Smaller choices stay as lines in the design.
Every decision row says who made it: `by: owner` or `by: agent`. A decision you made is as binding on later
sessions as one the owner made, and the owner can overturn it at any time.

## Approaches first

1. Come up with several real alternatives. Drop the weak ones: any that work against why the owner wants this,
   and any the existing code rules out.
2. If one remains, or the survivors differ only in things the owner would not notice, pick, and record the
   choice and the reason as a decision by you. In an existing codebase, build on what it already uses; a new
   pattern needs a reason.
3. If two or three remain that differ in something the owner would care about, or the choice is hard to undo,
   that is a decision card: each option with what it gives and what it costs, and your recommendation. Wait for
   the answer before writing the design. If they handed you the technical choices, tell them your pick in the
   start card and go on.

## The design document

Sections, each as long as it needs to be and no longer:

```
# Design: <cycle or project name>

## Overview
Two or three sentences: what this is, what it is not.

## Approach
What was chosen and why; the alternatives dropped, one line each.

## Parts and boundaries
- <part>: <responsibility>; depends on <what>; never touches <what>; serves <R1, R3>.

## Interfaces
The exact contracts between parts: names, inputs, outputs, errors. This is where parts meet, so be precise.

## Data
What is stored, where, in what shape, and what happens to data that already exists.

## Flow
How one request moves through the parts, in order.

## Risks and unknowns
What could make this design wrong, and the cheapest way to find out early.

## Requirement coverage
R1 → <part(s)>;  R2 → <part(s)>;  …
```

The parts live in this document, not as rows of their own. (A tracker made by an earlier version of this skill
may have design rows, `A1`, `A2`, …; leave them, and treat them like any other row.)

For a second or later cycle, do not write a second design. Extend the project's design document.

## Check it

- Every approved requirement appears in the coverage section.
- No part exists that serves no requirement.
- Every interface names what happens on failure.
- Existing data and existing users of changed interfaces are accounted for.
- The risks section says how each unknown gets tested early.

Then run the Builder review (`references/reviewers.md`) and sort what comes back. Questions that are the
owner's go out as decision cards, in one message. Everything else you fix or decide.

## When the design is settled

Save the document to the tracker, record the decisions (theirs and yours), and go on to the plan. There is no
approval stop here unless the owner asked for one; in that case add a decision row "Approve the design" with a
five-line summary and wait.
