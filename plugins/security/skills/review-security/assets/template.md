# Security review: <change, commit or PR>

Date: <YYYY-MM-DD> · Reviewer: <name or agent> · Diff: <range>

Class: <user content / URLs / data access / dependency / auth, headers, CSP / agent, CI / none>

## Sink search

| Pattern | Hits (file:line) | Verdict |
|---|---|---|
| dangerouslySetInnerHTML, innerHTML, eval, new Function | <...> | <safe because ... / finding F1> |
| rehype-raw, custom urlTransform, href or src from data | <...> | <...> |
| secrets in code or logs | <...> | <...> |

## Authorization

| New read or write | Enforced by | Checked how |
|---|---|---|
| <query or mutation> | <resolver, policy> | <...> |

## Findings

| # | Severity | Where | Reproduction (input and wrong result) | Status | Fix |
|---|---|---|---|---|---|
| F1 | <high> | <file:line> | <...> | <confirmed / suspected: missing proof> | <...> |

## Not reviewed

<What was out of reach and who covers it.>
