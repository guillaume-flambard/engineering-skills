---
name: plan-whole-project
description: "Scale the process of a code change to its risk and close it honestly: classify the change in one line (trivial, bounded, cross-module, high-risk), do only what that tier needs, and stop at \"ready for your check\" with a short checklist instead of a false \"done\". Use before a change that touches several modules, data, auth, secrets, migrations or a production deploy, or when asked \"is it done?\"."
license: MIT
---

# Plan the change as much as its risk needs, and no more

An agent's most common failure is a "done" that is not done: the happy path works, the error paths were never checked. The opposite failure is ceremony: specs, IDs and graphs for a change one person will read. The process grows with the risk, never with the size of the change or of the repository.

## Inputs

- The request, and the ticket it belongs to if there is one.
- The project's `AGENTS.md` and the code and tests the change touches.

## Steps

1. **Classify in one line, before writing anything.**


| Tier | Examples | What to do |
|---|---|---|
| T0 trivial | typo, comment, formatting, docs | edit, read the diff, run the relevant check |
| T1 bounded | an isolated feature, a config value, an app added or tuned | say in one sentence what will be true when it works, a failing test first when behaviour changes, the focused test, the diff |
| T2 cross-module | coordinated changes across modules, a moderate refactor | T1, plus five lines in the PR description: goal, what must not break, how it was checked, how to roll back, what is left out. The CI and the automated PR review where one runs |
| T3 high-risk | auth, permissions, secrets, personal data, migrations, destructive changes, backups, a deploy that can lose data or lock users out, a public contract | the plan below, and a second pass by someone or something that did not write the code |

Escalate the moment the change turns out to touch a T3 boundary.

2. **T3 only: a short plan before code.**

One page, in the PR description or the project's existing docs ([assets/template.md](assets/template.md)):

- **Goal** and the one sentence that will be true when it is finished.
- **Everything it touches**: every place the data lives (rows, files, third-party services, logs, backups) and what happens to each.
- **Acceptance**: each requirement with a check a test or a person can run.
- **Order**: what blocks the outcome first, what can wait.
- **Failure and recovery**: what happens if it stops halfway, and how to undo it.

3. **Close honestly, whatever the tier.**

- Every "checked" points to a command, a test or an observation someone can repeat. A check that could not run is "blocked", never "passed".
- Tests written by the implementer prove the happy path at best: for T2 and T3, check the error paths too.
- While something that blocks the outcome is still failing, say "in progress" and name it.
- When everything the agent controls passes, say **ready for your check**, with the shortest list of steps that lets the person see the result. "Done" comes after they have seen it.
- Work noticed on the way and outside the request is listed, not done.

## Mistakes

- The full ceremony for a small change. Classify first; the tier sets the process.
- Coding a T3 change from the request alone. Write the short plan first, even in five lines.
- "Tests pass" as proof of done. Check what the person asked for.

## Ready for the next step when

- [ ] The tier and its reason are written in one line.
- [ ] For T3, the short plan exists.
- [ ] Every "checked" points to something repeatable, and the report says "ready for your check" with its steps, or names what blocks.

## Evals

Trigger cases, quality cases and the last scores: [evals/plan-whole-project/](../../evals/plan-whole-project/).
