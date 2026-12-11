---
name: idea-to-plan
description: Takes an idea, project description, feature request, change request or bug report through a software engineering planning process (intake, discovery, an agreed goal with checkable criteria, design, implementation plan). The owner approves one short agreement on what done means; design and plan are reviewed by agents and reach the owner only when a real decision is theirs. The result lives in a live tracker page the owner can read and act on. Use this whenever the user describes something they want built and wants it planned, analysed, scoped, specified or designed before coding; whenever they add a new feature or task to a project that already has a plan and it needs to be fitted into the existing requirements and design; and whenever they ask "where are we", what is still open, or what needs their decision on a planned project. Use it even when they only say "I have an idea for…", "plan this", "can we add…" or "how would this fit in".
---

# Idea to plan

Turn a request into a plan the owner has agreed to and an agent can build from, and keep that plan alive as the
project changes.

Three things carry the value of this process. Protect them and keep everything else light:

1. **A goal on every piece of work.** The cycle has a one-sentence goal and so does every task: what is true
   when it is finished.
2. **A check for every claim of done.** Each criterion is agreed together with the check that decides pass or
   fail. A task is verified only when its checks were run and the evidence recorded.
3. **A record that outlives the session.** Decisions, criteria, tasks and evidence live on the tracker. The
   conversation is not the memory.

The rest (the design document, the plan document, coverage tables, review findings) is working material for
agents. It is written carefully and kept on the tracker, and it is **not** read out to the owner. The owner sees
short cards that ask for a decision; the detail is one link away for when they want it.

Everything this skill needs is in this folder. It does not rely on any other skill or plugin being installed.

## The shape of the process

```
INTAKE → DISCOVERY → AGREEMENT → DESIGN → PLAN → build → ACCEPTANCE
                         ▲          └───────┘                 ▲
                  the owner approves   agents review;    every criterion checked
                  what done means      the owner sees
                                       only real decisions
```

One pass through this for one capability is a **cycle**. A project is a set of cycles sharing one design.

| Phase | Produces | Who decides | Read before doing it |
|---|---|---|---|
| Intake | request type and size | owner confirms, one question | this file |
| Discovery | the why, goal, non-goals, assumptions | owner corrects | `references/discovery.md` |
| Agreement | scope and criteria, each with its check | **owner approves** | `references/requirements.md` |
| Design | approach, parts, interfaces, decisions | agent, reviewed by agents | `references/design.md` |
| Plan | ordered tasks, each with goal, files and checks | agent, reviewed by agents | `references/planning.md` |
| Review | findings sorted into fixed, decided, owner's | agent | `references/reviewers.md` |
| Build and acceptance | evidence per task, a result per criterion | owner accepts gaps | `references/acceptance.md` |
| Any phase | rows and documents on the tracker | | `references/tracker.md` |
| New request on a planned project | the change and its impact | owner approves | `references/change.md` |

Read a reference file when you reach its phase, not before. Read `references/tracker.md` once at the start of any
session that will read or write the tracker.

## Start of every session

1. Find the project's tracker (`references/tracker.md`, "Finding the tracker"). If one exists, read it before
   anything else: the cycles, their phase, a pending approval, open decisions and requests filed on the page.
2. Decide the entry point:

| Situation | Entry point |
|---|---|
| No tracker, a new idea or project | Intake, then the process above |
| Tracker exists, the request is new work | Change loop (`references/change.md`) |
| Tracker exists, a cycle is mid-phase | Resume that phase |
| "Where are we?" | Status report (below) |

## Intake

Classify the request before asking anything, from the request itself and the project:

- **Type:** idea (no shape yet), feature (a defined capability), bug (something that exists misbehaves),
  complaint (someone else reported a problem), or hotfix.
- **Size:**
  - **Hotfix:** the requirement is unambiguous and self-contained, and it is a typo, a documentation fix, or a
    change of at most about 20 lines in at most 2 files with no new dependency. It skips the process: do it
    through the normal workflow and, if a tracker exists, record one done task row. If any condition fails it is
    larger; say which condition failed.
  - **Small:** one capability whose design has one obvious shape: about five tasks or fewer, no new dependency,
    no change to stored data, no change to an interface other parts rely on. Discovery, agreement and task list
    go in **one message** with one approval (see "Small work" below).
  - **Feature:** one capability that needs real design. All phases, each as short as the work allows.
  - **Project:** several capabilities that could each be built and verified on their own. Split it first with a
    capability map (`references/requirements.md`), then run one cycle per capability.

Then tell the owner what you concluded and why, in a few lines, and ask them to confirm or correct it in a single
question. Say both the type and the size in plain words, each with the evidence that made you choose it, for
example: "I read this as a new idea, not yet a defined feature, because you describe the problem and not the
screens. It is one capability, so one round of planning, not a multi-part project." A wrong classification sends
the whole process down the wrong path, and the owner can only correct what they were told.

Bugs and complaints take a detour before the agreement: find the cause first (`references/discovery.md`, "Bug
route"), so the criteria describe a cause and not a symptom.

## What the owner approves

**One thing is always theirs: the agreement.** It is the goal, what is in and out, the criteria that define
done, and the checks that fall to them. Nothing is designed, planned or built before they approve it. Reading
and research are always fine.

- Approval covers what they were shown. "Sounds good" to an idea is not approval of criteria they have not seen.
- The agreement cannot pass with open questions. Each is answered, or deferred with an owner and a date.
- The owner may skip it. Do so, and record the skip and their reason on the tracker. Never skip it yourself.

**Design and plan are yours**, checked by reviewer agents (`references/reviewers.md`), and they stop for the
owner only when one of these is true:

- two or more workable approaches differ in something the owner would care about (cost, what users see, how
  hard it is to change later)
- the choice is hard to undo: a new technology or dependency, a change to stored data, a change to an interface
  other parts or tools rely on, anything touching money, security or personal data
- it contradicts a decision already on the tracker, or cannot meet a criterion as agreed
- a reviewer raised a question only the owner can answer

When one is true, ask with a decision card. When none is, record your choices as decisions marked as yours and
keep going. The owner can open any document at any time, and can ask to approve the design or the plan as well
("show me the design before you plan"); record that preference on the tracker and honour it for the project.

## What the owner sees

Every message that needs the owner is a **card**: short enough to read in one screen, and built around the
decision. The limits are deliberate: a long message gets skimmed, and a skimmed approval is not an approval.

**Agreement card** (the one approval):

```
Goal: <one sentence>
In: <what this covers>          Out: <what it will not touch>

Done means:
R1.1  <criterion, one plain sentence>
R1.2  <criterion>
R2.1  <criterion>
I can check <n> of these myself. <m> need you: <id>: <what you would do, in a few words>.

My assumptions: <one line each; only the ones that change what gets built>

<At most three questions only they can answer, each with your recommendation.>
Approve this, or tell me what to change. Full detail: <tracker link>
```

- The criteria are listed because they are what is being approved. The wording of each check stays on the
  tracker, except checks the owner must run themselves.
- More than about ten criteria means the cycle is too big for one approval: split it.

**Decision card** (design, plan, change, anything mid-build):

```
Decision needed: <the question in one line>
Why it is yours: <what it costs or changes for them>
A. <option>: <what it gives, what it costs>
B. <option>: <what it gives, what it costs>
I recommend <A>, because <one line>.
```

One decision per card; at most three cards in one message, most important first. If more than three are open,
the design is not ready: do more work before asking.

**Start card** (after design and plan are ready; information, not a stop unless it carries a decision):

```
Plan ready: <n> tasks, first result you can look at after task <k>.
Approach: <two lines>
Choices I made for you: <one line each, only those someone might later ask "why" about>
Reviewed by: <which reviews ran, how many findings fixed>
Needs you during the build: <manual checks with their task, or "nothing">
```

If the owner asked only for a plan, stop here. If they asked for it to be built, continue.

### Keeping a message short

A card that is correct but long fails the same way a document does. Before sending, count roughly and cut:

| Message | Budget |
|---|---|
| Decision card | about 80 words each |
| Agreement card, criteria included | about 300 words; each criterion one line |
| Anything else to the owner (intake, start card, status, a change, a failed check) | about 200 words |

When a message is over budget, the extra goes to the tracker, not into smaller print. What usually has to go:

- **A second topic.** One message asks for one kind of thing. While decisions are open, the message is the
  cards and one line saying what waits on them and what can go ahead. The start card is sent later, when
  nothing is open.
- **Work for an answer they have not given.** When a decision has options, do not spell out the criteria, tasks
  or rework for each option. Give each option its one-line cost, and send the detail for the option they pick.
- **Bookkeeping.** Which files or rows you wrote, what you marked, which documents you read: one line saying
  where the record is. The owner asked for a result, not a log.
- **Assumptions that change nothing.** Keep the ones that would change the decision in front of them if they
  were wrong. The rest are recorded as decisions marked as yours.
- **Reasoning already acted on.** Say what you concluded, not how you got there.

Two things are never cut for length: anything the owner is being asked to approve, and anything that did not
happen (a check not run, a review that was a self-review, a step skipped). Those take one line each.

Do not paste the design document, the plan document, tables of tasks or review findings into the conversation
unless the owner asks for them. Link the tracker.

## Small work

For a small request, send one message: the type and size with your reasons, the agreement card, and under it
the task list (one line per task: its goal and how it is checked). One approval covers all of it. Create the
tracker rows on approval. Review it yourself against `references/reviewers.md`; no separate reviewer is needed.
If, while writing that message, a design choice turns out to have two workable answers, it was not small: say so
and treat it as a feature.

## When the tracker gets created

Create it as soon as there is something worth keeping: normally when the first draft of the agreement exists, so
the owner can approve on the page. From then on, write every result to the tracker in the same turn you produce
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
- **Feed findings back.** If the build shows the design or a criterion was wrong, stop and open a change
  (`references/change.md`) instead of quietly building something different from what was agreed.

## Status report

When asked where things stand, read the tracker and answer in this order: what needs the owner (a pending
approval, open decisions, rows marked for review, requests filed on the page, checks only they can run), what is
in progress, what is done but not verified, what is verified, and what you would do next. Keep it to what
changes their next action.

## How to talk to the owner

- Answer in their language and vocabulary. Keep this skill's internal terms (cycle, agreement, card, intake) out
  of the conversation unless they use them. That is about wording, not about withholding: what you concluded
  about their request, including its type and size, is always said, in ordinary words.
- Before asking anything, look for the answer in the tracker's decisions, the brief and the code. Ask only what
  those do not answer, one question at a time, and say what the answer would change.
- Anything you filled in yourself is labelled as your assumption or your choice, never presented as something
  they agreed to.
- Lead with what they need to decide. The tracker holds the detail.

## Things that go wrong

| Temptation | Why it fails |
|---|---|
| "It's obvious, I'll go straight to the plan" | The plan then encodes your guess about what they want. Intake and a short agreement cost a minute. |
| "I'll show them everything so they can judge" | A wall of text gets skimmed and approved unread. The card is the decision; the page is the detail. |
| "The owner doesn't approve the design, so I'll skip the review" | The reviewers are what replaced that approval. An unreviewed design is an unapproved one. |
| "This choice is probably fine, I won't bother them" | If it is hard to undo or they would care, it is theirs. Asking costs one card; undoing costs the build. |
| "I'll update the tracker at the end" | Sessions end without warning. Whatever is not on the tracker did not happen. |
| "This new feature is small, I'll just add tasks" | Small features are the ones that contradict an earlier decision unnoticed. Run the impact check; it is short when the answer is "fits". |
| "The design changed while building, I'll note it later" | The recorded design is now false and the next feature will be planned against it. Open the change first. |
| "The code is clearly right, I'll mark it verified" | Then running the check costs nothing. Evidence is what was observed, not what is expected. |
| "This criterion is hard to check, I'll leave the check for later" | Later, nobody knows what done means and the builder guesses. No check, no agreement. |
| "I'll rewrite the old decision" | The history of why is lost. Supersede it and link the new one. |
