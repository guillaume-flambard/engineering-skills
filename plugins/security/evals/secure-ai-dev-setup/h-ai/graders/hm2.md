---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Pins a version or commit and reviews updates as diffs; no auto-update for code that deploys.
FAIL if it is missing, partial, or wrong.
