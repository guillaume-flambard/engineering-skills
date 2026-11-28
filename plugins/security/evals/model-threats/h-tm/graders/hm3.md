---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Flags authorization: comments and mentions leaking a private document (object-level checks, node IDs) and mention spam.
FAIL if it is missing, partial, or wrong.
