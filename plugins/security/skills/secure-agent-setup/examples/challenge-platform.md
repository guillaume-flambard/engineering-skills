<!-- Illustration distilled from a real project (a platform for technical challenges, November 2026). Names, paths, versions and open findings are left out on purpose. -->

# AI dev setup audit: a repository built with a coding agent

Scope: the repository's own agent setup. A developer's machine-wide setup is audited the same way but kept out of shared examples, because it describes personal configuration.

## Inventory (shape only, no secret values)

| Scope | Allow | Ask | Deny | Sandbox | Hooks |
|---|---|---|---|---|---|
| project | none | adding or removing a dependency | reading `.env` files, `git push`, merging a PR | on; network limited to the package registry; `.env` unreadable | refuse edits to generated files and the lockfile; run the checks before the agent may stop |

## Protections and their real limits

| Protection | Limit (vendor docs) |
|---|---|
| deny `Read(.env)` | covers the file tools and parsable shell commands, not a script that opens the file |
| sandbox | Bash only; the home directory stays readable unless denied; a failed command can retry outside unless that is turned off |
| deny `git push` | a prefix pattern: `git -C . push` does not match; the agent guard hook blocks force pushes in every form |
| project settings | apply only to a session started in that folder |

## Lethal trifecta

Private data: none in the repository (secret scan of the history: no leak). Untrusted content: dependency code, web pages, issues. Way out: the sandbox's network allow list. Leg broken: private data.

## What the audit proposes

- Turn the sandbox's unsandboxed retry off and deny reads of SSH keys, cloud credentials and the agent's own config (try it first: browser tests may need adjusting inside the sandbox).
- Add a secret scan before commit and a secret scan plus `pnpm audit` before push (measured: under one second each).
- Install the agent guard hook (tested: it refused a planted `.env` read and a force push).
- Enable the code host's free dependency alerts.

Each proposal waits for the repository owner's decision, which the decision log records.
