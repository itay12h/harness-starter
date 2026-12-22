---
name: plan
description: Turn an analysis or data task into plan.md at the repo root, with a source of truth and a check query, before anything is built. Use for anything non-trivial.
---

# Plan

Produce a plan a person will read line by line before anything is built.

## Steps

1. If the request is vague, interview the user first: ask one question at a time
   until you could write the spec yourself.
2. Read `CLAUDE.md` and `docs/fields.md`. For a broad question, fan out sub-agents to explore in parallel.
3. Fill in `plan.md` at the repo root, keeping its sections:
   - **Goal**, with a "done when" that comes back pass or fail.
   - **Source of truth**: the exact tables. Never an export or another artifact.
   - **Check query**: one SQL query that proves the output is right.
   - **Steps**: a numbered checklist of small steps.
   - **What is AI, what is code**: which steps are the same calculation every
     time (they go to `scripts/` with a test).
   - **Open questions.**
4. Stop. Do not build. Hand the plan back for review.
