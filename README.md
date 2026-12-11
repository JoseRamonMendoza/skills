# skills

Personal skills for Claude. Each folder is one skill: a `SKILL.md` with the instructions, plus the reference files,
templates and test cases it needs.

| Skill | What it does |
|---|---|
| [idea-to-plan](idea-to-plan/) | Takes an idea, feature request, change or bug through a planning process with owner approval, and keeps the result on a live tracker page. |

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
intake → discovery → requirements → design → plan → build → acceptance
```

- **You approve three times:** the requirements, the design and the plan. Nothing is designed before the requirements
  are approved, and nothing is built before the plan is.
- **Every requirement says how it will be checked:** each acceptance criterion has an id and a check (a test, a
  command, or a manual check with a named person). Every task names the criteria it verifies.
- **Done is not verified:** a task counts as verified only when its check was run and the result recorded. A closing
  step checks every criterion again on the finished result.
- **Later additions go through the same process:** a new feature or change gets its own requirements and is compared
  with the approved design. It either fits, extends the design, or conflicts with it; in the last case the design is
  not changed until you approve.
- **Small requests stay small:** a typo or a one-line fix skips the process.

### The tracker

The plan lives on a tracker page published as a Claude artifact: requirements, decisions, design parts, tasks and
change requests, with their status and evidence. On the page you can approve a step, record a decision, tick a task
and file a new request. Where artifacts are not available, the skill keeps the same data as files in the project.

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
| `references/` | One file per step: discovery, requirements, design, planning, change, acceptance, tracker |
| `assets/tracker.html` | The tracker page template |
| `evals/` | Six test cases, each with a prompt, input files and checks |
| `NOTICE.md` | The sources the process draws on |

### Limits

- Tested with one run per case, graded by the author of the skill, not independently.
- How reliably it starts without being named has not been tested. Other planning skills can start on the same kind
  of request, so name it when you want this process.
- It costs more than planning without it: in the test runs, roughly 15 to 25 percent more tokens.

## License

MIT, see [LICENSE](LICENSE). The sources each skill draws on are credited in its `NOTICE.md`.
