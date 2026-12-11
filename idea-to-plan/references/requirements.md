# Requirements

Requirements say what must be true when the work is done, in a form that can be checked. They do not say how.

## Capability map (project-sized work only)

If the request bundles several capabilities that could each be built and verified on their own, split it before
writing any requirement. Signs: the capabilities have their own users or data; the acceptance criteria fall into
groups that could ship separately; one could be cut without rewriting the others.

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
- The map is approved by the owner before any requirement is written, as part of Gate 1 for the first cycle.
  Getting the boundaries wrong is expensive; reviewing ten lines is not.

Each capability then becomes its own cycle, in build order.

## Writing a requirement

One requirement is one behaviour. Each gets a code (`R1`, `R2`, …), a one-line title, a short reason, and
acceptance criteria written in one of five sentence shapes:

| Shape | Form | Use for |
|---|---|---|
| Always | THE SYSTEM SHALL … | invariants |
| Event | WHEN <trigger>, THE SYSTEM SHALL … | responses to an input or event |
| State | WHILE <state>, THE SYSTEM SHALL … | behaviour that holds during a mode |
| Unwanted | IF <condition>, THEN THE SYSTEM SHALL … | errors, limits, misuse |
| Optional | WHERE <feature is present>, THE SYSTEM SHALL … | behaviour tied to a setting or variant |

"THE SYSTEM" may be any named part ("the save service", "the hangar screen"). The fixed shapes matter because
each criterion becomes a check later: a sentence that needs interpreting is two criteria, or not yet understood.

Write the **Unwanted** criteria deliberately. They are the ones that get forgotten: empty input, no network,
the action done twice, data from an older version, a limit reached.

Turn vague wishes into measurable ones and ask whether the target is right:

```
"Make loading faster"  →  WHEN the hangar opens on a mid-range phone, THE SYSTEM SHALL show the first
                           airplane within 2 seconds.   Is 2 seconds the right target?
```

## Every criterion says how it will be checked

A criterion nobody can check is a wish, and whoever builds it will end up guessing whether they are done. So
each criterion gets its own id (`R3.1`, `R3.2`, …) and a **check**: the way someone will later decide pass or
fail. Decide it now, while the owner is in the conversation, not at the end of the build.

| Check | Write | Use when |
|---|---|---|
| `test` | what the automated test asserts, and where such tests live in this project | the behaviour can be exercised in code |
| `command` | the command and the output that means pass | a build, a script, a query, a measurement |
| `manual` | the exact steps, what must be seen, and **who** does it | it needs a device, a running app, a person's eyes, or access you do not have |

Rules:

- Prefer a check the agent doing the work can run itself. A check only the owner can do is a cost on the owner;
  say so and keep those few.
- A manual check names the person and is precise enough that two people would agree on the result. "Looks
  right" is not a check; "the hangar shows the three decals saved in step 2, in the same slots" is.
- If a criterion has a number in it (a time, a size, a count), the check says how it is measured and on what.
- If you cannot think of any check, the criterion is not understood yet. Rewrite it or turn it into an open
  question; do not carry it forward as is.

Example:

```
R3  Decals survive reinstall
Why: players lose paid items today when they change device.

R3.1  WHEN a player signs in on a new device, THE SYSTEM SHALL show every decal they own within one sync.
      Check: test, decal sync tests: sign in with an empty local store, assert the loaded set equals the server set.
R3.2  IF the server copy and the device copy differ, THEN THE SYSTEM SHALL keep the server copy and log the conflict.
      Check: test, same suite: seed different copies, assert the server copy wins and one conflict entry is logged.
R3.3  WHILE the device is offline, THE SYSTEM SHALL show the last synced decals and mark them as not confirmed.
      Check: manual, owner, on a phone: sync, enable airplane mode, reopen the hangar; the decals are shown with
      the "not confirmed" mark.
```

## Scope

State what this cycle covers and, separately, what it will not touch. The "out" list prevents the quiet growth
that makes a feature a project.

## Questions and decisions

- Every question that came up while drafting is recorded with its answer and date once answered. This list is
  never emptied; a reversed answer is a new line.
- Every question still open is a **decision** row on the tracker, with the options and your recommendation.
- Gate 1 needs zero open questions. For each one the owner either answers it now, or defers it: the row then
  carries who owns it and by when, and the requirement it blocks is marked as depending on it.

## Check before Gate 1

- Does every goal from the brief have at least one requirement?
- Does every requirement trace to a goal? One that does not is scope nobody asked for.
- Does every criterion have an id and a check (test, command, or manual with a named person)? Gate 1 does not
  pass with a criterion that has none.
- How many checks can only the owner run? Tell them the number; it is work you are assigning to them.
- Does every requirement that takes input or talks to something external have an Unwanted criterion?
- Do any two requirements contradict each other?

## Gate 1

Show the owner: the scope (in and out), the requirements with their criteria and checks, the checks that fall to
them, the answered questions, and the assumptions that are yours. Ask for approval of exactly that. Approving
the requirements means approving how "done" will be decided. On approval, set the requirement rows to approved
and the cycle's requirements gate to approved on the tracker.
