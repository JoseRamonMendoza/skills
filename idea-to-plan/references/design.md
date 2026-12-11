# Design

The design says how the approved requirements will be met: which parts exist, what each is responsible for, and
how they talk to each other. It should be short. A design for code nobody has touched yet is a hypothesis, so
write what is needed to plan from and expect the build to correct it.

## Two kinds of record

Keep them separate, because they answer different questions:

- **The design document** is the current shape of the system: what exists and how it fits together. When the
  shape changes, the document is rewritten to describe the new shape. It never accumulates history.
- **Decisions** are how it got there: one row per choice that someone might later ask "why" about. A decision is
  never edited into a different decision. When it stops being true it is marked superseded and linked to the one
  that replaced it.

A choice deserves its own decision row when it adds or removes a technology or dependency, changes an interface
other parts or tools rely on, or contradicts a rule the project had. Smaller choices stay as lines in the design.

## Approaches first

Before writing the design, put the ways of building it in a message of their own:

1. Come up with several real alternatives. Drop the weak ones: any that work against why the owner wants this,
   and any the existing code rules out.
2. Sketch the two or three that remain, concretely enough to picture, grounded in what the project already
   does, with what each trades off.
3. Recommend one and say why. Ask which way to go. If they handed you the technical choices, say you will go
   with your pick.

If there is honestly one sensible way, say so and explain why the others do not fit. In an existing codebase,
build on what it already uses; a new pattern needs a reason.

## The design document

Sections, each as long as it needs to be and no longer:

```
# Design: <cycle or project name>

## Overview
Two or three sentences: what this is, what it is not.

## Approaches
The options considered, what each trades off, which was chosen and why.

## Parts and boundaries
- <part>: <responsibility>; depends on <what>; never touches <what>.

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

Each part also becomes a **design row** on the tracker (`A1`, `A2`, …), linked to the requirements it serves, so
a later change can point at exactly what it affects.

For a second or later cycle, do not write a second design. Extend the project's design document and add rows.

## Fresh-eyes check (project-sized work)

Before showing the design to the owner, have someone with no context try to plan from it. If you can start a
subagent, give it only the requirements and the design and ask: "List every question you would have to ask
before you could break this into tasks." Without subagents, reread it yourself as that builder.

Sort the questions:

- **Already answered** by the conversation or the code: put the answer in the document.
- **Minor**: a sensible builder could settle it without changing what gets built. Settle it and mark it in the
  document as your call.
- **The owner's**: only they can answer and the answer changes what gets built. Bring these in one message, most
  important first. This is the only round of questions the check produces.

## Check before Gate 2

- Every approved requirement appears in the coverage section.
- No part exists that serves no requirement.
- Every interface names what happens on failure.
- Existing data and existing users of changed interfaces are accounted for.
- The risks section says how each unknown gets tested early.

## Gate 2

Show the owner: the chosen approach and why, the parts and their boundaries, the decisions made (theirs and
yours, labelled), and the risks. Ask for approval of that. On approval, set the design rows and decisions to
approved or decided and the cycle's design gate to approved.
