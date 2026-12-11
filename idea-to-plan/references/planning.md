# Planning

The plan turns the design into ordered tasks. Write it for a capable engineer or agent who has seen neither
this codebase nor this conversation. They will write good code once they know the goal, the exact interface and
the exact check, and they will make a reasonable choice wherever the plan leaves one open. What they cannot know
is what you decided: which files, which names and signatures, which values from the criteria, which check proves
each task. The plan is that set of decisions and nothing else.

The plan's readers are builders. The owner gets the start card (`SKILL.md`, "What the owner sees"), not the
document.

## Before writing tasks

1. **Read only.** Read the design and the code it touches. Note the project's existing patterns and its own
   commands for building and testing; the plan uses those, not generic ones.
2. **File map.** List every file to create or change and what each is responsible for. One clear responsibility
   per file; files that change together live together; follow the codebase's existing layout.
3. **Dependency order.** Work out what must exist before what. Foundations first.

## Slice vertically

Prefer tasks that each deliver one working path through all the layers over tasks that build one whole layer.

```
Avoid                                Prefer
1. All the data structures           1. A player can save one decal (data + service + screen)
2. All the services                  2. A player can remove a decal
3. All the screens                   3. Saved decals load on startup
4. Connect everything
```

Every task leaves the project building and working. Put the riskiest task early: if the design is wrong, find
out before most of the work is done.

## Task size

A task is the smallest piece that has its own goal and its own check, and that a reviewer could accept or reject
on its own. Fold setup, configuration and documentation into the task that needs them.

Split a task when it touches more than about five files, needs more than three criteria, spans two independent
parts, or has "and" in its goal. A task that cannot be finished and verified in one sitting is not a task yet.

## What a task contains

Each task is a row on the tracker (`T1`, `T2`, …) and a section in the plan document:

```
### T4: Load saved decals on startup

Goal: when the hangar opens, a player sees the decals they saved earlier, in their slots.
Serves: R3, R5          Verifies: R3.1, R5.2          Depends on: T2
Files:
- Create:  Assets/Scripts/Decals/DecalLoader.cs
- Change:  Assets/Scripts/Decals/DecalService.cs (LoadAll)
- Test:    Assets/Scripts/Decals/Editor/Tests/DecalLoaderTests.cs

Interfaces:
- Uses:     DecalStore.ReadAll() : IReadOnlyList<DecalRecord>          (from T2)
- Provides: DecalLoader.Load(string airplaneId) : DecalSet             (used by T6)

Steps:
1. Write the test: Load returns an empty set, not null, for an airplane with no decals.
2. Run it; it should fail because DecalLoader does not exist.
3. Implement DecalLoader.Load with the signature above.
4. Run the test; it should pass.

Verify:
- R3.1: <the project's own test command for this test>  → passes
- R5.2: manual, owner: restart the hangar scene; the decals saved in T2 are shown in their slots.
```

Rules for the content:

- **Every task states its goal** in one sentence: what is true, for a user or for the next task, when it is
  finished. The goal is what the builder steers by when a step turns out not to fit the code; the steps are one
  way to reach it. A goal that only restates the title ("implement the loader") is missing.
- **Every task names the requirements it serves.** That link is what lets a later change find the affected tasks.
- **Every task names the criteria it verifies,** by id, and its Verify block has one line per criterion, taken
  from the check agreed with the owner. This is how the builder knows when to stop: the task is finished when
  those lines pass, not when the code looks complete. A task that verifies no criterion (scaffolding, a
  refactor) says what observable result proves its goal instead.
- **Interfaces are exact.** A task's implementer may see only their own task; the Uses/Provides lines are how
  they learn the names and types their neighbours use.
- **A step is one action with a checkable result,** and it lets the implementer write exactly one reasonable
  thing. Give the signature and the test's assertions with the criterion's exact values; leave the body to
  them. Include a body only for an algorithm the signature and test do not determine.
- **Verification is a command and the output that means it passed,** or a precise manual check naming who does
  it. If something cannot be verified in this environment, the task says so in advance.
- Use the project's own version control and conventions. Do not assume git, commit steps, or branches unless the
  project uses them, and do not put check-in steps in the plan if the owner approves check-ins separately.

A line that decides nothing is a gap: "handle edge cases", "add validation", "write tests for the above", "TBD".
A plan longer than the code it describes has written the code instead. Both are failures.

If a criterion arrives without a check, do not invent one silently: the check is part of what the owner agreed
to. Flag it and ask, with your proposed check, as a decision card.

## Checkpoints

After every two or three tasks, add a checkpoint: the build passes, the tests pass, the path built so far works
end to end. A checkpoint is where the owner can look before the work goes further; the start card names the
first one.

## Plan document

```
# Plan: <cycle name>

Goal: the cycle's goal, one sentence.
Design: the design document this plan implements.
Global constraints: project-wide rules every task inherits (versions, naming, platform limits), one line each.

## Likely trouble
The five inputs or conditions the criteria imply but no task's check exercises, most likely first. For each,
add the check to the task that owns the code.

## File map
## Tasks        (T1 … Tn, with checkpoints between groups)
## Criterion coverage
## What can run in parallel
Independent slices can; shared data changes and dependency chains cannot. Tasks sharing an interface can once
the interface is fixed.
```

## Never overwrite a plan in progress

If the cycle already has a plan with unfinished tasks: the same work being revised is updated in place; different
work stops and asks. Unfinished tasks may be mid-build in another session, and their state exists nowhere else.

## Check it

1. **Coverage:** write the table of every criterion id against the task whose Verify block checks it, and put
   it in the plan document.

   ```
   | Criterion | Checked in | How |
   |-----------|------------|-----|
   | R3.1      | T4         | test |
   | R3.2      | T4         | test |
   | R3.3      | acceptance | manual, owner |
   | R5.1      | —          | NOT COVERED |
   ```

   A criterion with no task is either given to a task, or deliberately left to the closing acceptance step
   (typical for manual checks on the finished whole). "Not covered" may not remain.
2. **Goals:** every task has one, and its Verify lines would fail if the goal were not met.
3. **Steps:** each step lets the implementer write exactly one reasonable thing, and none carries a body the
   signature and test already determine.
4. **Consistency:** names, signatures and types used in later tasks match where they were defined.
5. **Likely trouble:** each line has a check in a task. An empty list means you looked and found none.
6. **Proportion:** if code blocks are most of the document, replace bodies with signatures and assertions.

Then run the Critic review (`references/reviewers.md`) and sort what comes back.

## When the plan is settled

Write the task rows and the plan document to the tracker, set the cycle's phase to `build`, record the reviews
on the cycle. If the review left decisions that are the owner's, send only those decision cards, with one line
saying which tasks wait on them and which can start; the start card follows once they are answered. Otherwise
send the start card. It carries: the number of tasks and the first checkpoint, the approach in
two lines, the choices you made for the owner, which reviews ran, and every manual check that will need them,
with its task. If the owner asked to approve plans, add a decision row "Approve the plan" and wait; otherwise
the tasks are open work.
