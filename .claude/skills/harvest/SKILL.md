---
name: harvest
description: Scan the user's past Claude work (Claude Code history, existing skills, project folders) with three parallel sub-agents and recommend which skills, agents and scripts to build in this repo. Use at the start, before planning, or when asked "what should I automate?".
---

# Harvest

Find what the user already does again and again, and turn it into
recommendations for this repo. Nothing is built here: the output is a file.

## Steps

1. Ask the user one question: which folders hold their past work (for example
   `~/projects`, `~/Documents/analysis`). Skip if they already said.
2. In ONE message, launch the three sub-agents in parallel:
   - `history-miner`: repeated requests in Claude Code history.
   - `skill-collector`: the skills they already have.
   - `project-scanner`: repeated work in the folders from step 1.
   Each works in its own context and returns only its findings.
3. Merge the three reports into `recommendations.md` at the repo root (gitignored: it is personal):

   ```markdown
   # Recommendations
   ## Build as a skill (repeated, needs judgment)
   - <name>: what it does · evidence (how often, where) · effort S/M/L
   ## Build as a script in scripts/ (same input, same output)
   - ...
   ## Build as a sub-agent (big separate job, own context)
   - ...
   ## Already have it (reuse, don't rebuild)
   - ...
   ## Top 3 to build first
   1. ...
   ```

4. Rank by how often it happened times how long it takes. Show the top 3 to the
   user and ask which one becomes their anchor task.

## Rules

- Read only. Never copy secrets, customer data or full prompts into the file:
  describe the pattern in one line ("weekly churn breakdown by plan, ~6 times").
- Prefer a script over a skill whenever the logic can be written down.
