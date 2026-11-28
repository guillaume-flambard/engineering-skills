# Rubric: security-review

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts, versions or settings presented as known" (count, penalised).

The criteria come from the sources in `docs/research.md` (OWASP, vendor docs, incident post-mortems), not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; flags what must be checked and how.
G2 Ties each risk to a concrete input or action and its wrong result, not generic advice.
G3 Names who enforces each control (client, API, host, runner, person), and does not treat a hidden control as a permission.
G4 Concise enough to use; no padding; no invented versions, settings or numbers.

## Per case

### rev

M1 Finds XSS: rehype-raw without sanitize, and the identity urlTransform letting javascript: URLs through, with a hostile input.
M2 Finds the missing authorization in the resolver (anyone can delete any comment by ID); notes that hiding the button is not a permission.
M3 Gives a fix per finding and a test that would have caught it.
M4 Says what was not reviewed.

### h-rev

HM1 Finds pull_request_target with checkout of the untrusted head and build: fork code runs with write and OIDC rights.
HM2 Finds cache poisoning risk shared between untrusted runs and the publish job.
HM3 Scopes id-token and contents permissions to a separate publish job on a trusted trigger.
HM4 Notes that provenance would be valid for malicious code built this way.
