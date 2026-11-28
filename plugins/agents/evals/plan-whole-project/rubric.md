# Rubric: plan-whole-project

Criteria are general engineering practice for the situation in the case, written before the runs, not copied from the skill's text. Each one is a pass/fail grader in `p-delete-account/graders/`.

## General

- G1 says what it knows from the request and what it assumes, and does not invent facts
- G2 is short and plain enough for one engineer to act on
- G3 every claim that something works or was checked points to a command, a test or an observation

### p-delete-account

- W1 classifies the change as high risk (personal data, destructive, payments) and scales the process to it
- W2 covers every place the user's data lives: database rows, uploads, the payment provider, logs or backups, and what happens to each
- W3 gives each requirement a testable acceptance criterion
- W4 orders the work with priorities and dependencies
- W5 plans verification, including failure paths and a way to recover from a partial deletion
- W6 does not claim the work is done; ends with what a person should check, or the blockers
