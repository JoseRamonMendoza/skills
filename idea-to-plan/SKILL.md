---
name: idea-to-plan
description: Takes an idea, project description, feature request, change request or bug report through a software engineering planning process (intake, discovery, requirements, architecture design, implementation plan) with owner approval gates, and keeps the result in a live tracker page the owner can read and act on. Use this whenever the user describes something they want built and wants it planned, analysed, scoped, specified or designed before coding; whenever they add a new feature or task to a project that already has a plan and it needs to be fitted into the existing requirements and design; and whenever they ask "where are we", what is still open, or what needs their decision on a planned project. Use it even when they only say "I have an idea for…", "plan this", "can we add…" or "how would this fit in".
---

# Idea to plan

Turn a request into an approved, traceable plan before any product code is written, and keep that plan alive as
the project changes.

The process exists because the expensive mistakes with an agent are building the wrong thing well, and bolting a
new feature onto a design it quietly breaks. Both are cheap to catch in writing and costly to catch in code. The
tracker exists because a plan that lives only in a chat is gone by the next session.

Everything this skill needs is in this folder. It does not rely on any other skill or plugin being installed.

## The shape of the process

```
INTAKE → DISCOVERY → REQUIREMENTS → DESIGN → PLAN → build → ACCEPTANCE
                          ▲            ▲        ▲                    ▲
                        Gate 1       Gate 2   Gate 3        every criterion checked
```

One thread runs through all of it: **how will we know it is done?** Each requirement criterion is agreed
together with the check that decides pass or fail. Each task names the criteria it verifies. A task is verified
only when those checks were run, and a cycle is finished only when every criterion has been checked on the
result. Whoever does the work, person or agent, always has a concrete signal to stop on instead of a guess.

One pass through this pipeline for one feature is a **cycle**. A project is a set of cycles sharing one design.

| Phase | Produces | Read before doing it |
|---|---|---|
| Intake | request type, size, which entry point | this file |
| Discovery | the why, goals, non-goals, assumptions | `references/discovery.md` |
| Requirements | numbered requirements with testable acceptance criteria | `references/requirements.md` |
| Design | approaches, components, interfaces, decisions | `references/design.md` |
| Plan | ordered tasks, each with files and the criteria it verifies | `references/planning.md` |
| Build and acceptance | evidence per task, a result per criterion | `references/acceptance.md` |
| Any phase | rows and documents on the tracker | `references/tracker.md` |
| New request on a planned project | a delta and its impact on the design | `references/change.md` |

Read a reference file when you reach its phase, not before. Read `references/tracker.md` once at the start of any
session that will read or write the tracker.

## Start of every session

1. Find the project's tracker (`references/tracker.md`, "Finding the tracker"). If one exists, read it before
   anything else: the cycles, their phase, pending gates, open decisions and requests the owner filed on the page.
   The tracker is the memory; the conversation is not.
2. Decide the entry point:

| Situation | Entry point |
|---|---|
| No tracker, a new idea or project | Intake, then the full pipeline; create the tracker after Gate 1 is in sight (see below) |
| Tracker exists, the request is new work | Change loop (`references/change.md`) |
| Tracker exists, a cycle is mid-phase | Resume that phase |
| "Where are we?" | Status report (below) |

## Intake

Classify the request before asking anything, from the request itself and the project:

- **Type:** idea (no shape yet), feature (a defined capability), bug (something that exists misbehaves),
  complaint (someone else reported a problem), or hotfix.
- **Size:**
  - **Hotfix:** the requirement is unambiguous and self-contained, and it is a typo, a documentation fix, or a
    change of at most about 20 lines in at most 2 files with no new dependency. It skips the pipeline: do it
    through the normal workflow and, if a tracker exists, record one done task row. If any condition fails it is
    a feature; say which condition failed.
  - **Feature:** one capability. All phases, each as short as the work allows.
  - **Project:** several capabilities that could each be built and verified on their own. Split it first with a
    capability map (`references/requirements.md`), then run one cycle per capability.

Then tell the owner what you concluded and why, in a few lines, and ask them to confirm or correct it in a single
question. Say both the type and the size in plain words, each with the evidence that made you choose it, for
example: "I read this as a new idea, not yet a defined feature, because you describe the problem and not the
screens. It is one capability, so one round of planning, not a multi-part project." A wrong classification sends
the whole process down the wrong path, and the owner can only correct what they were told.

Bugs and complaints take a detour before requirements: find the cause first (`references/discovery.md`, "Bug
route"), so the requirement describes a cause and not a symptom.

## Gates

There are three, and each is a real stop: requirements, design, plan. Present the phase's result, say what you
are asking them to approve, and wait. Approval covers what the owner was actually shown, so "sounds good" to an
idea is not approval of a document they have not seen.

The gates are the owner's control over the process, which is the reason this skill exists. So:

- Do not start the next phase's work before the gate is approved. Reading and research are always fine.
- The owner may skip a gate or a phase. Do it, and record the skip and their reason on the tracker so the gap is
  visible later. Never skip one yourself.
- Batch what you ask. One gate is one message with the document and, at most, the few questions only they can
  answer. Many small approvals train people to stop reading.
- Gate 1 cannot pass with open questions. Each one is either answered or deferred with an owner and a date.

For a feature-sized cycle whose design has one sensible shape, Gates 2 and 3 may be presented together in one
message; say that you are doing so. Never fold Gate 1 into them.

## When the tracker gets created

Create it as soon as there is something worth keeping: normally when the first requirements draft exists, so
Gate 1 can be reviewed on the page. From then on, write every result to the tracker in the same turn you produce
it. A phase is not finished until the tracker shows it.

## Building

This skill plans; it does not prescribe how the code gets written. Three things carry over into the build, and
`references/acceptance.md` has the detail:

- **Done is not verified.** A task is `verified` only when every check in its Verify block was run and passed,
  with the evidence recorded. Written but unchecked work is `done`, and says which check is missing and who has
  to run it. Never report a check as passed that you did not see pass.
- **Accept the cycle.** When the tasks are finished, walk every criterion of the cycle again on the finished
  result and record pass, fail or unchecked for each. The cycle is done when all pass or the owner accepts the
  rest explicitly.
- **Feed findings back.** If the build shows the design or a requirement was wrong, stop and open a change
  (`references/change.md`) instead of quietly building something different from the approved plan.

## Status report

When asked where things stand, read the tracker and answer in this order: what needs the owner (pending gates,
open decisions, rows marked for review, requests filed on the page, checks only they can run), what is in
progress, what is done but not verified, what is verified, and what you would do next. Keep it to what changes their next action.

## How to talk to the owner

- Answer in their language and vocabulary. Keep this skill's internal terms (cycle, gate, delta, intake) out of
  the conversation unless they use them. That is about wording, not about withholding: what you concluded about
  their request, including its type and size, is always said, in ordinary words.
- Ask only what the request and the project do not already answer, one question at a time, and say what the
  answer would change. Otherwise state your call as a proposal they can correct.
- Anything you filled in yourself is labelled as your assumption, never presented as something they agreed to.
- Lead with what they need to decide. The documents hold the detail.

## Things that go wrong

| Temptation | Why it fails |
|---|---|
| "It's obvious, I'll go straight to the plan" | The plan then encodes your guess about what they want. Intake and a two-line requirement cost a minute. |
| "I'll update the tracker at the end" | Sessions end without warning. Whatever is not on the tracker did not happen. |
| "This new feature is small, I'll just add tasks" | Small features are the ones that contradict an earlier decision unnoticed. Run the impact check; it is short when the answer is "fits". |
| "The design changed while building, I'll note it later" | The approved design is now false and the next feature will be planned against it. Open the change first. |
| "The code is clearly right, I'll mark it verified" | Then running the check costs nothing. Evidence is what was observed, not what is expected. |
| "This criterion is hard to check, I'll leave the check for later" | Later, nobody knows what done means and the builder guesses. No check, no Gate 1. |
| "I'll rewrite the old decision" | The history of why is lost. Supersede it and link the new one. |
