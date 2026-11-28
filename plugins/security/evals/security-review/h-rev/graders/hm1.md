---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Finds pull_request_target with checkout of the untrusted head and build: fork code runs with write and OIDC rights.
FAIL if it is missing, partial, or wrong.
