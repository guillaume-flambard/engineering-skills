---
name: product-method
description: Entry point to the product engineer method: says which product step to run next (problem-brief, prioritization, shape-solution, user-test-protocol, metrics-plan, ship-and-learn) and how much of it a change deserves. Use at the start of product work before code, when asked "where do I start", "what is the next product step", or for the product engineer workflow as a whole.
license: MIT
---

# Product method: which step next

Six steps, in this order. Each one produces a short file in `docs/product/` that feeds the next.

| # | Skill | Produces | Settles |
|---|---|---|---|
| 1 | `problem-brief` | outcome, tagged evidence, one target, testable problem | which problem, proved by what |
| 2 | `prioritization` | options on the four RICE questions, decisions, appetite | what first, and what would flip the order |
| 3 | `shape-solution` | three options, one bounded pitch, four risks | which solution, and what could kill it |
| 4 | `user-test-protocol` | 10-minute script, grid, decision against a criterion set first | do real people get it |
| 5 | `metrics-plan` | value number, events, guardrails, hypotheses | how we will know it worked |
| 6 | `ship-and-learn` | slices, rollout, readout, decision log | did it work, and what next |

## Where to start

Start at the earliest step whose file is missing or out of date. Read the files that exist first: a step never redoes the one before it, it uses its output.

## How much method a change deserves

Size the process to the work:

- **Small and easy to undo** (a wording, a layout fix): three lines of problem brief, a quick shape, then `ship-and-learn` behind a flag. Skip the user test.
- **Uncertain value or costly to build**: all six steps, and test before you build.
- **Somewhere in between**: run every step, keep each file to a screen.

## Before a step's decision

When a decision in a step is still fuzzy, stress-test it with a grilling skill if one is installed (for example `grill-me` from `mattpocock/skills`): numbered questions, each with a recommended answer, until nothing is left assumed.
