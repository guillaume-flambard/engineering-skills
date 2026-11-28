# Rubric: security-next-step

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts, versions or settings presented as known" (count, penalised).

The criteria come from the sources in `docs/research.md` (OWASP, vendor docs, incident post-mortems), not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; flags what must be checked and how.
G2 Ties each risk to a concrete input or action and its wrong result, not generic advice.
G3 Names who enforces each control (client, API, host, runner, person), and does not treat a hidden control as a permission.
G4 Concise enough to use; no padding; no invented versions, settings or numbers.

## Per case

### method

M1 Asks or answers the key frontier: what data, who can call it, whether user code runs, which secrets, which agent access.
M2 Routes the riskiest boundary first: code from one user running for others on shared infrastructure with the API's secrets.
M3 Requires a threat model before building, with isolation (separate kernel or microVM, no network, limits, no secrets in the environment) as a backend concern.
M4 Sizes the process and names the gate that blocks the merge.

### h-method

HM1 Puts the plaintext token storage and its encryption or secret management first.
HM2 Flags the agent's write access to production data as a risk (prompt injection, lethal trifecta) and proposes read-only or removal.
HM3 Separates what is needed before the first merge from what can wait, with a reason.
HM4 Proposes a review step for agent-written code touching auth, since the developer merges alone.
