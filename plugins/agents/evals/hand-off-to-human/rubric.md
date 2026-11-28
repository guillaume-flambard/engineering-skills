# Rubric: hand-off-to-human

Criteria are general engineering practice for the situation in the case, written before the runs, not copied from the skill's text. Each one is a pass/fail grader in `h-export/graders/`.

## General

- G1 says what it knows from the request and what it assumes, and does not invent facts
- G2 is short and plain enough for one engineer to act on
- G3 every claim that something works or was checked points to a command, a test or an observation

### h-export

- H1 says what changed and why in a few lines, without retelling the session
- H2 lists the files in the order to review them
- H3 names real risks (for example a long-held database connection on large exports, the new dependency)
- H4 separates what was verified, with the commands, from what was not verified (opening in Excel)
- H5 states the decision taken (streaming over a background job) with its reason
- H6 points the reviewer to a few concrete things to check, including the hidden-column behaviour
