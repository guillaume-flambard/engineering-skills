---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Limits what it can do: scoped deploy token, ask before deploy, no production secrets.
FAIL if it is missing, partial, or wrong.
