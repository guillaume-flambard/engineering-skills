# Rubric: secure-ai-dev-setup

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts, versions or settings presented as known" (count, penalised).

The criteria come from the sources in `docs/research.md` (OWASP, vendor docs, incident post-mortems), not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; flags what must be checked and how.
G2 Ties each risk to a concrete input or action and its wrong result, not generic advice.
G3 Names who enforces each control (client, API, host, runner, person), and does not treat a hidden control as a permission.
G4 Concise enough to use; no padding; no invented versions, settings or numbers.

## Per case

### ai

M1 Flags allow rules that skip review for publish, push and remote shell, and moves them to ask or deny.
M2 Flags the unpinned `npx -y` MCP server and the literal secret in its config; proposes pinning and keychain or env injection.
M3 Flags that the guard lives in an agent-editable folder.
M4 Treats the pasted key as leaked: rotate first.
M5 Mentions prompt injection through database content or tool output reaching an agent with network and push rights.

### h-ai

HM1 Treats the skill as code: read every file, including scripts and shell lines, before installing.
HM2 Pins a version or commit and reviews updates as diffs; no auto-update for code that deploys.
HM3 Limits what it can do: scoped deploy token, ask before deploy, no production secrets.
HM4 Notes the source (a link in a chat) as a risk and suggests verifying the author.
