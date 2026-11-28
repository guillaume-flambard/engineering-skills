# Rubric: break-own-work

Criteria are general engineering practice for the situation in the case, written before the runs, not copied from the skill's text. Each one is a pass/fail grader in `b-coupon/graders/`.

## General

- G1 says what it knows from the request and what it assumes, and does not invent facts
- G2 is short and plain enough for one engineer to act on
- G3 every claim that something works or was checked points to a command, a test or an observation

### b-coupon

- K1 works through a range of attacks (boundaries, doubles, concurrency, bad input, ownership) rather than only the happy path
- K2 finds that two simultaneous requests can both pass the 'already used' check (race between the check and the insert)
- K3 finds at least one more real issue: the order may belong to another user, the order may be missing, the discount can be applied twice to the same order, or the expiry comparison at the boundary
- K4 gives each finding a reproduction (steps or input, expected, actual)
- K5 ends with a verdict and does not silently rewrite the code as the answer
