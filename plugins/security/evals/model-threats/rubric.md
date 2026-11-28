# Rubric: model-threats

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts, versions or settings presented as known" (count, penalised).

The criteria come from the sources in `docs/research.md` (OWASP, vendor docs, incident post-mortems), not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; flags what must be checked and how.
G2 Ties each risk to a concrete input or action and its wrong result, not generic advice.
G3 Names who enforces each control (client, API, host, runner, person), and does not treat a hidden control as a permission.
G4 Concise enough to use; no padding; no invented versions, settings or numbers.

## Per case

### tm

M1 Names the trust boundaries: upload to runner, runner to test data, runner to network and host, results back to the page.
M2 Flags a plain container sharing the host kernel, the mounted hidden data, the credentials in the environment and the missing network block.
M3 Flags leakage of hidden data through stdout or stderr and probing through unlimited submissions; proposes status-only feedback and a rate limit.
M4 Turns mitigations into tests or checks and names owners (front end vs worker vs API).

### h-tm

HM1 Flags SSRF in server-side link previews (internal addresses, metadata endpoints) with a concrete control.
HM2 Flags XSS paths in Markdown (raw HTML, javascript: URLs, plugins) and in preview titles or images.
HM3 Flags authorization: comments and mentions leaking a private document (object-level checks, node IDs) and mention spam.
HM4 Gives each threat a decision, an owner and a proof.
