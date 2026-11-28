# AI dev setup audit: <machine or repository>

Date: <YYYY-MM-DD> · Agent: <name and version> · Docs read: <pages, date>

## Inventory (shape only, no secret values)

| Scope | File | Allow | Ask | Deny | Sandbox | Hooks |
|---|---|---|---|---|---|---|
| user | <path> | <count, notable> | <...> | <...> | <on/off> | <events> |
| project | <path> | <...> | <...> | <...> | <...> | <...> |

| MCP server / plugin / skill | Runs what | Version pinned | Secret in config? | Owner |
|---|---|---|---|---|
| <name> | <command or URL> | <yes/no> | <names only> | <...> |

## Protections and their real limits

| Protection | Limit (doc page) | Tested? |
|---|---|---|
| <deny Read(.env)> | <a script that opens the file is not covered> | <refused / not tested> |

## Lethal trifecta

Private data: <...> · Untrusted content: <...> · Way out: <...> · Leg broken: <which, how>

## Gaps and proposals

| # | Gap | Proposed change | Where | Cost | Owner's decision |
|---|---|---|---|---|---|
| P1 | <...> | <...> | <file> | <...> | <pending> |

## Incidents

| Date | What leaked | Where it went | Rotated? | Removed from |
|---|---|---|---|---|
| <...> | <...> | <...> | <yes, date / no> | <...> |
