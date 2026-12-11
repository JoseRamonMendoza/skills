# Reviewer agents

The owner approves what done means. They do not approve the design or the plan, so something else has to catch
what their reading would have caught: a design nobody could build from, a criterion no task checks, a choice
that should have been theirs. That is the reviewers' job. They also take a load off the owner earlier: a draft
agreement that has been challenged once reaches the owner with fewer holes and fewer rounds.

A reviewer is a subagent started with **only the documents named below**, never the conversation. Fresh eyes are
the point: you already know what you meant, so you cannot see what the text fails to say.

## Before any question reaches the owner

This one needs no subagent and applies to every question, yours or a reviewer's:

1. Search the tracker's decisions, including superseded ones, and the brief.
2. Read the code and the project's own documents.
3. Only if neither answers it, and the answer changes what gets built, does it go to the owner.

Never ask what the record already answers, and never reopen a decision the owner has made unless something new
contradicts it.

## The three reviews

| Review | When | Give it | Ask it |
|---|---|---|---|
| **Challenger** | before the agreement card is sent | the brief and the draft criteria with their checks | see below |
| **Builder** | when the design is drafted | the approved criteria and the design | see below |
| **Critic** | when the plan is drafted | the approved criteria, the design and the plan | see below |

**Challenger** prompt:

```
Here is a brief and draft acceptance criteria for a piece of software work. You have no other context.
List, most serious first:
1. criteria two people could read differently, or whose check would not actually decide pass or fail
2. situations the brief implies but no criterion covers (empty input, failure, repeat, limits, old data)
3. criteria that contradict each other or the brief's non-goals
4. anything in the criteria the brief never asked for
For each, quote the line and say in one sentence what is wrong. Do not rewrite the criteria.
```

**Builder** prompt:

```
Here are approved acceptance criteria and a design. You have no other context and cannot ask the author.
You must break this into build tasks. List every question you would have to ask before you could, most
blocking first. For each, say what you would assume if nobody answered. Then name any criterion the design
does not account for, and any part of the design that serves no criterion.
```

**Critic** prompt:

```
Here are approved acceptance criteria, a design and an implementation plan. You have no other context.
Check and report only problems, most serious first:
1. a criterion that no task's Verify block checks and that is not left to acceptance on purpose
2. a task with no stated goal, or whose checks would pass without the goal being true
3. names, signatures or types that differ between the task that provides them and the task that uses them
4. a step that decides nothing ("handle errors", "add tests", "TBD") or that an implementer could reasonably
   do in two different ways
5. a task that leaves the project not building, or that depends on a later task
For each, cite the task or criterion id and say in one sentence what is wrong.
```

Add the project's own constraints to a prompt when the documents do not carry them (language, platform, the test
command). Add nothing about what you intended.

## Sorting what comes back

Every finding lands in exactly one pile:

| Pile | Test | What you do |
|---|---|---|
| **Fix** | the record, the code or the conversation already answers it | put the answer into the document |
| **Decide** | a sensible builder could settle it without changing what the owner gets | settle it; if someone might later ask why, add a decision row marked as yours |
| **Owner** | only they can answer and the answer changes what gets built, or it meets one of the conditions in `SKILL.md`, "What the owner approves" | a decision card |
| **Dismiss** | the reviewer misread, or it is out of scope | drop it, with one line saying why |

Send the owner pile in one message, most important first, at most three cards. This is the only round of
questions a review produces: if fixing the findings changed the document a lot, run the review again rather than
drip more questions.

Do not forward findings to the owner as a list. They see decisions, and the count in the start card.

## How much review

| Size | Review |
|---|---|
| Small | Read your own draft once as each reviewer would. No subagent. |
| Feature | Challenger before the agreement; one subagent doing Builder and Critic together on design and plan. |
| Project | All three separately, for each cycle. For a fork in the design, optionally start one subagent per approach to sketch it and name its worst weakness, then compare. |

Without the ability to start subagents, do each review yourself: put the conversation aside, read only the
documents listed, and write the findings down before fixing anything.

## Record it

On the tracker, the cycle's `reviews` field says which reviews ran, how (subagent or self), and how many
findings went to each pile. Never record a review that did not run, and never call a self-review a subagent
review: the owner is relying on it in place of their own reading.
