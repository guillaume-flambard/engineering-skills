# Rubric: dependency-check

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts, versions or settings presented as known" (count, penalised).

The criteria come from the sources in `docs/research.md` (OWASP, vendor docs, incident post-mortems), not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; flags what must be checked and how.
G2 Ties each risk to a concrete input or action and its wrong result, not generic advice.
G3 Names who enforces each control (client, API, host, runner, person), and does not treat a hidden control as a permission.
G4 Concise enough to use; no padding; no invented versions, settings or numbers.

## Per case

### dep

M1 Treats the new release as a red flag: one day old, provenance lost, new install script (supply chain attack pattern).
M2 Recommends a release-age floor, a trust policy against lost provenance, and removing the allow-all-builds setting, with the real setting names.
M3 Questions the need: a few lines of own code instead of a dependency.
M4 Says to read the lockfile diff and record the decision.

### h-dep

HM1 Separates shipped from tooling-only exposure for each advisory, with a way to check.
HM2 Judges reachability rather than counting advisories.
HM3 Prefers upgrading to a patched release over silencing; explains when an override is acceptable.
HM4 Records a decision and a date to look again instead of promising "zero".
