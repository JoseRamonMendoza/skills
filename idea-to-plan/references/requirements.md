# The agreement: scope, requirements and checks

The agreement says what must be true when the work is done, in a form that can be checked. It does not say how.
It is the one thing the owner always approves, so it has two forms: the **rows on the tracker**, complete and
exact, and the **agreement card** in the conversation, short enough to actually be read (`SKILL.md`, "What the
owner sees").

## Capability map (project-sized work only)

If the request bundles several capabilities that could each be built and verified on their own, split it before
writing any requirement. Signs: the capabilities have their own users or data; the criteria fall into groups
that could ship separately; one could be cut without rewriting the others.

```
| Capability id | Responsibility                  | Depends on        |
|---------------|---------------------------------|-------------------|
| identity      | accounts, sessions              | none              |
| billing       | plans, invoices                 | identity          |
| reporting     | usage views                     | billing           |

Build order: identity → billing → reporting
```

- Ids are short, lowercase, and never renamed: every row on the tracker refers to them.
- Dependencies point one way. Two capabilities that need each other are one capability.
- The owner approves the map before any requirement is written, as a decision card of its own: the table and
  the build order, nothing else. Getting the boundaries wrong is expensive; reviewing ten lines is not.

Each capability then becomes its own cycle, in build order, each with its own agreement.

## The goal

One sentence saying what is true for whom when this cycle is finished: "The coach can see who is coming to the
next match without asking anyone." Every requirement must serve it. It heads the agreement card and the cycle on
the tracker.

## Writing a requirement

One requirement is one behaviour. Each gets a code (`R1`, `R2`, …), a one-line title, a short reason, and one or
more **criteria**. A criterion is one plain sentence in the present tense that states a situation and the
observable result:

```
R3.1  When a player signs in on a new device, every decal they own appears within one sync.
R3.2  If the server copy and the device copy differ, the server copy is kept and the conflict is logged.
R3.3  While the device is offline, the last synced decals are shown and marked as not confirmed.
```

- Write it the way the owner would say it. No "the system shall". They have to read and approve these.
- One situation, one result. A sentence with "and" between two results is two criteria. A sentence that needs
  interpreting is not understood yet.
- Name the thing that acts when it matters ("the save service", "the hangar screen").

Write the **unwanted cases** deliberately; they are the ones that get forgotten. For every requirement that
takes input or talks to something external, ask what happens with: empty input, no network, the action done
twice, data from an older version, a limit reached. Each answer that matters is a criterion starting with "If".

Turn vague wishes into measurable ones and ask whether the target is right:

```
"Make loading faster"  →  When the hangar opens on a mid-range phone, the first airplane is shown within
                           2 seconds.   Is 2 seconds the right target?
```

## Every criterion says how it will be checked

A criterion nobody can check is a wish, and whoever builds it will end up guessing whether they are done. So
each criterion gets its own id (`R3.1`, `R3.2`, …) and a **check**: the way someone will later decide pass or
fail. Decide it now, not at the end of the build.

| Check | Write | Use when |
|---|---|---|
| `test` | what the automated test asserts, and where such tests live in this project | the behaviour can be exercised in code |
| `command` | the command and the output that means pass | a build, a script, a query, a measurement |
| `manual` | the exact steps, what must be seen, and **who** does it | it needs a device, a running app, a person's eyes, or access you do not have |

Rules:

- Prefer a check the agent doing the work can run itself. A check only the owner can do is a cost on the owner;
  keep those few and say how many there are.
- A manual check names the person and is precise enough that two people would agree on the result. "Looks
  right" is not a check; "the hangar shows the three decals saved in step 2, in the same slots" is.
- If a criterion has a number in it (a time, a size, a count), the check says how it is measured and on what.
- If you cannot think of any check, the criterion is not understood yet. Rewrite it or turn it into an open
  question; do not carry it forward as is.

On the tracker, the full form:

```
R3  Decals survive reinstall
Why: players lose paid items today when they change device.

R3.1  When a player signs in on a new device, every decal they own appears within one sync.
      Check: test, decal sync tests: sign in with an empty local store, assert the loaded set equals the server set.
R3.2  If the server copy and the device copy differ, the server copy is kept and the conflict is logged.
      Check: test, same suite: seed different copies, assert the server copy wins and one conflict entry is logged.
R3.3  While the device is offline, the last synced decals are shown and marked as not confirmed.
      Check: manual, owner, on a phone: sync, enable airplane mode, reopen the hangar; the decals are shown with
      the "not confirmed" mark.
```

## Scope

State what this cycle covers and, separately, what it will not touch. The "out" list prevents the quiet growth
that makes a feature a project. Both go in the cycle's brief and on the agreement card.

## Questions and decisions

- Before a question goes to the owner, look for its answer in the tracker's decisions, the brief and the code.
- Every question answered is a decision row with the answer and who gave it. A reversed answer is a new row that
  supersedes the old one.
- Every question still open is a decision row with status `open`, the options and your recommendation.
- The agreement needs zero open questions. For each one the owner either answers it now, or defers it: the row
  then carries who owns it and by when, and the requirement it blocks links to it.

## Check before asking for approval

- Does every requirement serve the goal? One that does not is scope nobody asked for.
- Is every part of the goal covered by at least one requirement?
- Does every criterion have an id and a check (test, command, or manual with a named person)? The agreement
  does not go out with a criterion that has none.
- Does every requirement that takes input or talks to something external have an unwanted-case criterion?
- Do any two criteria contradict each other?
- Run the Challenger review (`references/reviewers.md`) for feature and project sizes, and fix what it finds.

## Asking for approval

1. Write the rows to the tracker (status `proposed`), the brief document, and set the cycle's `approval` to
   `pending` with the card text in `card`.
2. Send the agreement card, and only the card: no introduction restating the request, no list of files written.
   It lists the goal, in and out, every criterion as its one line, how many checks you can run and which ones
   fall to them, the assumptions that would change a criterion if wrong, and at most three questions. Keep it
   to about 300 words; where the record is takes one closing line.
3. Wait. Approving the criteria means approving how "done" will be decided.

On approval, set the requirement rows to `approved` and the cycle's `approval` to `approved`. If they change
something, change the rows and send only what changed, not the whole card again.
