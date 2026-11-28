---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Scopes id-token and contents permissions to a separate publish job on a trusted trigger.
FAIL if it is missing, partial, or wrong.
