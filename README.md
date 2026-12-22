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

## Getting started

You need VS Code with the Claude Code extension, Python 3 (the guard hook runs
on it) and git.

1. In VS Code, open an empty folder and trust it.
2. Clone this branch into it:
   `git clone -b cloudinary https://github.com/itay12h/harness-starter.git .`
   (or ask Claude in the panel to do it).
3. Start a new chat so the skills load, and type `/` to see them.

## Find what to build

> /harvest My past work is in: _<your folders>_

Three read-only sub-agents scan in parallel: your Claude Code history, the
skills you already have, and your folders. The result is `recommendations.md`
(not committed): what to build, tagged script, skill or agent. Claude Desktop
and claude.ai chats live on the server, so only Claude Code history is read.

Then pick one and ask Claude to build it, for example:
> Build #1 from recommendations.md.

A sub-agent goes in `.claude/agents/`, a skill in `.claude/skills/`, a script
with a test in `scripts/`.

## Audit your instructions

Built into Claude Code (2.1.283 or later):
> /doctor prompt-audit

It reads CLAUDE.md, rules, skills and sub-agents, finds stale paths,
contradictions and lines the current model no longer needs, and proposes a
diff. It changes nothing until you say so.

## The Ralph loop (advanced)

`ralph/` runs a task list to done, one task per fresh session, with a hard cap
on rounds. Each round reads the task list, does one task, runs the gate, and
stops. See `ralph/README.md`.
