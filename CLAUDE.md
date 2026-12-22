# CLAUDE.md

> Loaded at the start of every session. Keep it lean (under 200 lines).
> Every rule here should come from a real mistake. Deep detail goes in `docs/`.

## Project

<!-- Replace with one paragraph: what this analysis or model answers, for whom,
     and how often it runs. -->
Anchor task: _<one sentence: the question this repo answers>_

## Data sources (source of truth)

- Warehouse: Snowflake, connection name `default` (from `~/.snowflake/connections.toml`).
  Never put a password, token or account secret in any file in this repo.
- Source tables: _<e.g. analytics.revenue_daily>_. Build on these, not on
  exports, CSVs or other artifacts.
- Field meanings: `docs/fields.md`. Read it before writing any query.

## Rules

- Read only from production schemas. Writes go to a sandbox schema
  (`SANDBOX_<your name>`) and nowhere else. The `security_guard` hook enforces this.
- Every number needs a check: the check query in `plan.md` must pass before you
  call anything done.
- Logic that never changes goes in `scripts/` as code with a test, not in a prompt.
- Same mistake twice? Propose one new line for this file or for `docs/`.

## How we work here

- **Plan first.** Use the `plan` skill. It writes `plan.md` at the repo root.
  A person reads every line before anything is built.
- **Validate.** `bash scripts/validate.sh` runs the tests. The Stop hook runs it too.
- **Separate checker.** Use the `data-reviewer` sub-agent before you call it done.

## Reference docs (read when relevant)

- `docs/fields.md`: the fields this task uses and what each one means
