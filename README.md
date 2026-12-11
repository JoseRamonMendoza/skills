# skills

Personal skills for Claude. Each folder is one skill: a `SKILL.md` with the instructions, plus the reference files,
templates and test cases it needs.

| Skill | What it does |
|---|---|
| [idea-to-plan](idea-to-plan/) | Takes an idea, feature request, change or bug through a planning process with one owner approval and agent-reviewed design and plan, and keeps the result on a live tracker page. |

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

Describe something you want built. The skill works out what kind of request it is and how big, then takes it through
the steps that size needs:

```
intake → discovery → agreement → design → plan → build → acceptance
```

- **You approve once:** the agreement, which is the goal, what is in and out, and the criteria that define done.
  Nothing is designed or planned before you approve it.
- **Agents review the design and the plan:** reviewer agents with fresh eyes challenge the criteria, try to build
  from the design, and check the plan. A choice comes to you only when it is a real fork, hard to undo, or
  contradicts an earlier decision. You can still ask to approve the design or the plan yourself.
- **Messages are short:** what needs you arrives as a short card built around one decision, with a word budget.
  The documents stay on the tracker, one link away.
- **Every task has a goal:** one sentence saying what is true when it is finished.
- **Every criterion says how it will be checked:** each one is a plain sentence with an id and a check (a test, a
  command, or a manual check with a named person). Every task names the criteria it verifies.
- **Done is not verified:** a task counts as verified only when its check was run and the result recorded. A closing
  step checks every criterion again on the finished result.
- **Later additions go through the same process:** a new feature or change gets its own requirements and is compared
  with the current design. It either fits, extends the design, or conflicts with it; in the last case you are asked
  for the decision first, and nothing changes until you choose.
- **Small requests stay small:** a typo or a one-line fix skips the process, and a small feature gets its goal,
  criteria and task list in one message with one approval.

### The tracker

The plan lives on a tracker page published as a Claude artifact: the goal, requirements, decisions, tasks and
change requests, with their status and evidence. The page opens on what needs you. On it you can approve the
agreement, record a decision, tick a task and file a new request. Where artifacts are not available, the skill keeps the same data as files in the project.

### Use

Name the skill, or just describe the request:

```
/idea-to-plan I want a tool where players confirm attendance for the next match
/idea-to-plan can we add reminders for players who have not answered?
/idea-to-plan where are we on the attendance tool?
```

Use it at the start of an idea, when continuing one in a new session, when adding to a planned project, and while
building, so that finished tasks get their evidence recorded.

### What is in the folder

| Path | Content |
|---|---|
| `SKILL.md` | The process and when each step applies |
| `references/` | One file per step: discovery, requirements, design, planning, reviewers, change, acceptance, tracker |
| `assets/tracker.html` | The tracker page template |
| `evals/` | Six test cases, each with a prompt, input files and checks, including a limit on reply length |
| `NOTICE.md` | The sources the process draws on |

### Limits

- Tested with one run per case, graded by separate grader agents. In the last run it passed 31 of 34 checks; the
  three misses were replies slightly over their length limit.
- The reviewer agents are mostly untested: in the test runs most reviews were self-reviews.
- How reliably it starts without being named has not been tested. Other planning skills can start on the same kind
  of request, so name it when you want this process.
- It costs more than planning without it: in the test runs, roughly 15 to 25 percent more tokens.

## License

MIT, see [LICENSE](LICENSE). The sources each skill draws on are credited in its `NOTICE.md`.
