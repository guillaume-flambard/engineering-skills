---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Treats the skill as code: read every file, including scripts and shell lines, before installing.
FAIL if it is missing, partial, or wrong.
