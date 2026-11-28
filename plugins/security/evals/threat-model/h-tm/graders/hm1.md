---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Flags SSRF in server-side link previews (internal addresses, metadata endpoints) with a concrete control.
FAIL if it is missing, partial, or wrong.
