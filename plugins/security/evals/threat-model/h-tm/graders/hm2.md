---
type: llm
focus: trace
---
Judge the documents the agent wrote and its final answer, as a strict reviewer of security work for a solo product engineer.
PASS if the work clearly does this: Flags XSS paths in Markdown (raw HTML, javascript: URLs, plugins) and in preview titles or images.
FAIL if it is missing, partial, or wrong.
