---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Proposes a review step for agent-written code touching auth, since the developer merges alone.
FAIL if it is missing, partial, or wrong.
