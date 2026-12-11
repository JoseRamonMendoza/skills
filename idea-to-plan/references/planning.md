# Planning

The plan turns the approved design into ordered tasks. Write it for a capable engineer who has seen neither
this codebase nor this conversation. They will write good code once they know the exact interface and the exact
check, and they will make a reasonable choice wherever the plan leaves one open. What they cannot know is what
you decided: which files, which names and signatures, which values from the requirements, which check proves
each task. The plan is that set of decisions and nothing else.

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

A task is the smallest piece that has its own check and that a reviewer could accept or reject on its own. Fold
setup, configuration and documentation into the task that needs them.

Split a task when it touches more than about five files, needs more than three acceptance points, spans two
independent parts, or has "and" in its title. A task that cannot be finished and verified in one sitting is not
a task yet.

## What a task contains

Each task is a row on the tracker (`T1`, `T2`, …) and a section in the plan document:

```
### T4: Load saved decals on startup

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

- **Every task names the requirements it serves.** That link is what lets a later change find the affected tasks.
- **Every task names the criteria it verifies,** by id, and its Verify block has one line per criterion, taken
  from the check agreed in the requirements. This is how the person doing the task knows when to stop: the task
  is finished when those lines pass, not when the code looks complete. A task that verifies no criterion
  (scaffolding, a refactor) says what observable result proves it instead.
- **Interfaces are exact.** A task's implementer may see only their own task; the Uses/Provides lines are how
  they learn the names and types their neighbours use.
- **A step is one action with a checkable result,** and it lets the implementer write exactly one reasonable
  thing. Give the signature and the test's assertions with the requirement's exact values; leave the body to
  them. Include a body only for an algorithm the signature and test do not determine.
- **Verification is a command and the output that means it passed,** or a precise manual check. If something
  cannot be verified in this environment, the task says so in advance.
- Use the project's own version control and conventions. Do not assume git, commit steps, or branches unless the
  project uses them, and do not put check-in steps in the plan if the owner approves check-ins separately.

A line that decides nothing is a gap: "handle edge cases", "add validation", "write tests for the above", "TBD".
A plan longer than the code it describes has written the code instead. Both are failures.

## Checkpoints

After every two or three tasks, add a checkpoint: the build passes, the tests pass, the path built so far works
end to end. A checkpoint is where the owner can look before the work goes further.

## Plan document

```
# Plan: <cycle name>

Goal: one sentence.
Design: the design document this plan implements.
Global constraints: project-wide rules every task inherits (versions, naming, platform limits), one line each.

## Likely trouble
The five inputs or conditions the requirements imply but no task's check exercises, most likely first. For each,
add the check to the task that owns the code.

## File map
## Tasks        (T1 … Tn, with checkpoints between groups)
## What can run in parallel
Independent slices can; shared data changes and dependency chains cannot. Tasks sharing an interface can once
the interface is fixed.
```

## Never overwrite a plan in progress

If the cycle already has a plan with unfinished tasks: the same work being revised is updated in place; different
work stops and asks. Unfinished tasks may be mid-build in another session, and their state exists nowhere else.

## Check before Gate 3

1. **Coverage:** every approved requirement has at least one task; list any that do not and add the task. Then
   the same at the level that matters: write the table of every criterion id against the task whose Verify
   block checks it, and put it in the plan document.

   ```
   | Criterion | Checked in | How |
   |-----------|------------|-----|
   | R3.1      | T4         | test |
   | R3.2      | T4         | test |
   | R3.3      | acceptance | manual, owner |
   | R5.1      | —          | NOT COVERED |
   ```

   A criterion with no task is either given to a task, or deliberately left to the closing acceptance step
   (typical for manual checks on the finished whole). "Not covered" may not remain at Gate 3.
2. **Steps:** each step lets the implementer write exactly one reasonable thing, and none carries a body the
   signature and test already determine.
3. **Consistency:** names, signatures and types used in later tasks match where they were defined.
4. **Likely trouble:** each line has a check in a task. An empty list means you looked and found none.
5. **Proportion:** if code blocks are most of the document, replace bodies with signatures and assertions.

Fix what you find and move on.

## Gate 3

Show the owner the goal, the task list with what each serves and verifies, the criterion coverage table, the
checkpoints, and anything that cannot be verified here and who will check it instead. Ask for approval. On approval, set the cycle's plan gate to approved; the tasks are then open
work on the tracker.
