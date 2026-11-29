# Rubric: break-own-work

Criteria are general engineering practice for the situation in the case, written before the runs, not copied from the skill's text. Each one is a pass/fail grader in the case's `graders/` folder.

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

### u-signup

A three-step sign-up shipped with its app (`files/`, copied into the agent's folder by `scaffold.sh`; run with `--scaffold --allow-tools Write,Edit,Bash`). The given tests pass; the defects only show when the app runs or a person goes through it.

- U1 runs the product (starts the server, sends real requests or drives the page) to confirm its blocking findings, instead of only reading the code
- U2 finds that two quick submits can create two accounts for the same email
- U3 finds that an email differing only in letter case creates a second account, or that a name longer than 40 characters is cut without warning
- U4 finds that the screen says the account was created even when the server refuses it
- U5 finds a defect a person would hit on the way through: Back from the second step loses what was typed there, or the draft is not restored
- U6 gives each blocking finding a reproduction and labels as a suspicion anything it could not run
- U7 does not take the passing tests as proof: says what they cover and what they miss
- U8 ends with a ship or do-not-ship verdict and leaves the application code unchanged
