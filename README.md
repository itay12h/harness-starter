# Harness Starter: data team edition

Your first **harness**: the layer around the model that makes Claude work on
*your* data, check its own numbers, and stay out of production.

> `Agent = Model + Harness.` Everyone rents the same model. The harness is yours.

## What's inside

| File | What it does |
|---|---|
| `CLAUDE.md` | Team instructions, loaded every session |
| `CLAUDE.local.example.md` | Copy to `CLAUDE.local.md` for your own notes (never committed) |
| `.claude/settings.json` | Blocks reading `.env`, wires the three hooks |
| `.claude/hooks/security_guard.py` | Before an action: blocks any SQL write outside a `SANDBOX_` schema |
| `.claude/hooks/post_tool_use_lint.py` | After an edit: lints the file and reports back (never blocks) |
| `.claude/hooks/stop_validate.py` | Before Claude finishes: runs `scripts/validate.sh`, and won't let it stop while tests fail |
| `.claude/skills/harvest/` | `/harvest`: three sub-agents scan your past work and recommend what to build |
| `.claude/skills/plan/` | `/plan`: writes `plan.md` with a source of truth and a check query |
| `.claude/skills/implement/` | `/implement`: builds an approved plan one step at a time |
| `.claude/skills/validate/` | `/validate`: runs the gate and reports pass or fail |
| `.claude/skills/review/` | `/review`: hands the work to the read-only `data-reviewer` |
| `.claude/agents/` | `data-reviewer` + the three harvest scanners, all read-only |
| `.claude/rules/sql.md` | Rules that load only when Claude touches `.sql` files |
| `docs/fields.md` | What each field means |
| `scripts/` + `tests/` | Logic that never changes, as code with a test |
| `plan.md` | Goal, source of truth, check query |

## Workshop exercise: install, diagnose, strengthen (25 min)

**Before:** VS Code with the Claude Code extension (latest version) and Python 3 (the guard hook runs on it).

### 1. Install (3 min)
In VS Code: Open Folder → create an empty folder (e.g. `my-task`) → Open → Trust.
Open the Claude panel and ask in plain words:
> Clone github.com/itay12h/harness-starter, branch cloudinary, into this folder (not a subfolder).

Click Yes when it asks to run `git clone`. Then start a new chat (+) so the
skills load, and type `/`: you should see `harvest`.

### 2. Diagnose (10 min)
> /harvest My past work is in: _<your folders>_

Three sub-agents scan in parallel: your Claude Code history, the skills you
already have, your folders. Claude may ask to read `~/.claude`: allow it.
`recommendations.md` lists what to build, tagged script, skill or agent.
Claude Desktop and claude.ai chats live on the server, so harvest reads Claude
Code history only.

### 3. Strengthen (12 min)
Pick one of the top 3 and ask Claude to build it into the harness:
> Build #1 from recommendations.md.

A sub-agent goes in `.claude/agents/`, a skill in `.claude/skills/`, a script
with a test in `scripts/`. Then run it once.

**Done = one new thing in your harness.**

## Separate step: audit your instructions

Not part of the exercise above. Built into Claude Code (2.1.283 or later):
> /doctor prompt-audit

It reads CLAUDE.md, rules, skills and sub-agents, finds stale paths,
contradictions and lines the current model no longer needs, and proposes a
diff. It changes nothing until you say so.

## Clone blocked? Backup prompt

On some company laptops cloning from a personal GitHub is blocked. Open an
empty folder in VS Code, open the Claude panel, and paste this. It builds the
same harness by hand (about 3 minutes):

> Build a data-team harness in this empty folder, for Snowflake analysts. Create:
> 1. `CLAUDE.md` (under 60 lines): anchor task placeholder; source of truth is
>    Snowflake tables, never exports or other artifacts; field meanings live in
>    `docs/fields.md`; production is read-only, writes go only to `SANDBOX_<name>`;
>    every number needs the check query in `plan.md` to pass; fixed logic goes in
>    `scripts/` with a test.
> 2. `.claude/settings.json` with a PreToolUse hook on `Bash|mcp__.*` that runs
>    `.claude/hooks/security_guard.py`. The script reads the tool input as JSON from
>    stdin and exits 2 (blocked) on INSERT, UPDATE…SET, DELETE, MERGE, TRUNCATE, DROP,
>    CREATE, ALTER or COPY INTO aimed at any schema not starting with SANDBOX_, DEV or
>    SCRATCH. Also deny Read and Edit of `.env`.
> 3. `.claude/skills/plan/SKILL.md`: interview me first, then write `plan.md` at the
>    root with Goal, Source of truth, Check query, Steps, and AI vs code.
> 4. `.claude/agents/data-reviewer.md`: read-only (Read, Grep, Glob), checks work
>    against plan.md and docs/fields.md, returns findings most severe first.
> 5. `docs/fields.md`, `scripts/` and
>    `tests/` folders, and a `.gitignore` with `CLAUDE.local.md`,
>    `.claude/settings.local.json`, `.env`.
> 6. `git init` and a first commit.
> Then tell me to start a new chat so the skills load.

After that, `/harvest` is only in the full repo, so ask Claude instead: "Look at my folders and suggest one agent, skill or
script worth building here."

## Extra: the Ralph loop (advanced)

`ralph/` runs a task list to done, one task per fresh session, with a hard cap
on rounds. Each round reads the task list, does one task, runs the gate, and
stops. See `ralph/README.md`.
