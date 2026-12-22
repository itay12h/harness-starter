---
name: implement
description: Execute an approved plan one task at a time, validating each step and logging progress. Use after a plan is reviewed.
---

# Implement

Work the approved `plan.md`, one task at a time.

## Loop

For each unchecked task, in order:

1. Make the smallest change that completes it.
2. Run its validation step (from the plan).
3. If it fails, fix it before moving on. Never batch failures.
4. Check the box in the plan and add one line under it
   (what changed · what you ran · the result).

When every task is checked and the gate passes, say so. Don't declare done early —
the `Stop` hook runs the gate and sends you back if it isn't actually done.
