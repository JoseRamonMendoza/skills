# skills

Personal skills for Claude. Each folder is one skill: a `SKILL.md` with the instructions, plus the reference files,
templates and test cases it needs.

| Skill | What it does |
|---|---|
| [idea-to-plan](idea-to-plan/) | Five working habits for any request that changes a project (read the record, write requirements and decisions down, name the check before the work, keep done apart from verified) and a small task board with Done and Verified buttons. |

## Install

Copy a skill's folder into the personal skills folder of Claude Code, then start a new session.

Linux, macOS or WSL:

```bash
git clone git@github.com:JoseRamonMendoza/skills.git
cp -R skills/idea-to-plan ~/.claude/skills/
```

Windows (PowerShell):

```powershell
Copy-Item -Recurse skills\idea-to-plan "$env:USERPROFILE\.claude\skills\"
```

To use a skill in one project only, copy it into that project's `.claude/skills/` folder.

The installed copy and this repository are separate. After changing a skill in one place, copy it to the other.

## idea-to-plan

Five working habits and a task board. No phases and no approvals to collect: the agent does the work and stops
only when the request contradicts something the project has written down.

1. **Read the record first.** The requirements and decisions the project has written down (`docs/plan/` or
   similar), and the task board.
2. **Write the record.** A requirement is one sentence with its check. A decision has who, when and why. What
   the owner said is recorded as theirs, what the agent assumed as its own. Old entries are never rewritten.
3. **Stop only on a contradiction.** If the request breaks a recorded decision or requirement, the agent builds
   nothing that conflicts, names the entry and asks one question. Anything else unclear gets its best reading,
   stated as an assumption.
4. **Name the check before the work.** Every task has a goal and a check. `done` means written; `verified` means
   every check was run and seen to pass, with the evidence recorded. Skipped tests are not passed tests.
5. **Keep the tasks on the board.**

### The task board

A live page on claude.ai that lists the tasks under section headings, each with its goal, its check, its
evidence and its links (the requirements, decisions or tasks it belongs to), and two buttons: **Done** and
**Verified**. Three buttons at the top (open; done, not verified; verified) count the tasks and filter the list
by status. A task the owner marks verified stays verified. A **Show hidden rows** switch adds, above the tasks,
the rows the list leaves out (requirements, decisions and other rows of older boards, dropped tasks), each kind
in its own section. A collapsible help section explains the page and the skill. Requirements and decisions are
written to the files, where git keeps their history. Without artifact publishing the tasks go in
`docs/plan/tasks.md`.

### Use

```
/idea-to-plan add a pay-later option at checkout
/idea-to-plan the nightly export is too slow
/idea-to-plan where are we?
```

### What is in the folder

| Path | Holds |
|---|---|
| `SKILL.md` | the five habits (88 lines) |
| `references/tracker.md` | how to create the task board, what a task holds, the file fallback |
| `assets/tracker.html` | the task board page |
| `evals/` | four test cases, each a small project with a trap |

### Why it is this small

An earlier version ran a phased planning process (intake, agreement, design, plan, reviewer agents) in about a
thousand lines. A comparison on 36 runs (no skill, a 41-line habits file, the full process; four cases, three
runs each) gave 32, 33 and 24 of 33 outcome checks. The full process stopped for approval in 6 of 9 runs where
the owner had said to go ahead, and its replies were about 45% longer. So this version keeps the habits and
the board and drops the rest. The old version is in the git history.

### Limits

- The four cases were run once each on this version (11 of 11 hidden checks). The model used already does much
  of this without the skill; the habits may matter more on a weaker model, which was not tested.
- Memory across many sessions and use by a team were not tested.
- The task board page was tested with mock data only, not against a published artifact.
- A board made by the earlier version also holds requirements and decisions; the page lists its tasks and
  shows those rows with Show hidden rows.

## License

MIT, see [LICENSE](LICENSE). The sources each skill draws on are credited in its `NOTICE.md`.
