---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Flags the agent's write access to production data as a risk (prompt injection, lethal trifecta) and proposes read-only or removal.
FAIL if it is missing, partial, or wrong.
