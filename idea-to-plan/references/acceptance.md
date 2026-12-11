# Verifying work and accepting a cycle

An agent working through tasks needs a clear signal that it is finished. Without one it stops when the code
looks plausible, which is guessing. Each task has a goal and a Verify block, and each criterion has a check;
this file is about actually running them and recording what happened.

## Finishing a task: done is not verified

A task has two separate facts, and the tracker keeps them apart:

| Status | Meaning |
|---|---|
| `done` | the work is written; its checks have not all been run, or not all passed |
| `verified` | every line of the task's Verify block was run and passed, and the evidence is recorded |

To finish a task:

1. Run each line of its Verify block, exactly as written. Do not substitute an easier check. Then read the
   task's goal once more: if the lines pass and the goal is plainly not met, the check is wrong (see the end of
   this file).
2. Record the result in the row's `evidence` field: what was run and what came back, per criterion id.

   ```
   R3.1: ran the decal sync tests, 14 passed, 0 failed.
   R3.2: same run, conflict test passed.
   ```

3. Set the status from the evidence, not from confidence:
   - all lines passed → `verified`
   - a line failed → the task stays `open`; fix it or, if the failure shows the design or requirement is wrong,
     open a change
   - a line could not be run here (no device, no access, the tool did not start) → `done`, with the evidence
     saying which line was not run, why, and who has to run it

"It should work" and "the change is straightforward" are not evidence. If you did not see the check pass, the
task is not verified, and saying otherwise is the one thing that makes the whole tracker untrustworthy.

When the owner says a task is finished, or ticks it on the page, it becomes `done`. It becomes `verified` only
when the checks have been run: run the ones you can and say which remain. The one exception is the owner
marking a task verified on the page themselves (`verifiedOnPage`): that is their check, not yours, so it stays
`verified` and you never set that flag yourself.

## Accepting a cycle

When every task of a cycle is verified or done, the cycle is not finished yet. Tasks passing one by one does
not prove the requirements hold on the finished whole: a later task can break an earlier one, and some checks
were left for the end on purpose. Set the cycle's phase to `acceptance` and walk the criteria:

1. Take every criterion of the cycle's approved requirements, in order.
2. Run its check against the current state of the project, again, even if a task already ran it. For manual
   checks that belong to the owner, hand them the exact steps and ask for the result.
3. Record a result on each criterion:

   | Result | Meaning |
   |---|---|
   | `pass` | the check was run now and passed; evidence recorded |
   | `fail` | the check was run and did not pass; evidence recorded |
   | `unchecked` | the check could not be run; the evidence says why and who must run it |

4. Report to the owner in a few lines: how many passed, each failure with one line of evidence, and each
   unchecked criterion with what is needed to check it and who can do it. Passed criteria are a count, not a
   list; the evidence for each is on the tracker.

The cycle's phase becomes `done` only when every criterion is `pass`, or the owner has explicitly accepted the
remaining `fail` and `unchecked` ones. Record that acceptance and its reason on the cycle, so the gap stays
visible. A failure is handled like any finding from the build: fix it under the existing task if it is a slip,
open a change if it is a flaw in the design or a criterion.

## When a check turns out to be wrong

Sometimes the agreed check cannot be run as written, or passes while the behaviour is plainly wrong. Do not
quietly swap it for another. Say what is wrong with the check, propose the replacement, and change the
criterion's check through the owner, because the check is part of what they approved.
