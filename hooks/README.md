# Optional hooks

Small, readable checks that run on their own, so a rule does not depend on anyone remembering it. **All are off until you install them.** Git hooks come first: they protect the repository whatever AI tool is used, or none. Agent hooks cover only what Git cannot see: what the agent runs and reads before anything is committed.

## Read before you enable one

A hook is code that runs on your machine with your rights, every time it fires. Installing someone's hooks is installing their software. Before you enable any hook here or elsewhere:

1. Read the whole file. These are short on purpose (the agent guard is about 100 lines, standard library only, no network).
2. Check what it reads and writes: these hooks read only their input and write only to stderr.
3. Run its test and see it pass, then plant the thing it blocks and see it refused.
4. Pin the version you read (copy the file, or record the commit). An update is new code: read the diff.

## What each hook blocks, and its proof

| Hook | Blocks | Proof | Tested with |
|---|---|---|---|
| `git/lefthook.example.yml` pre-commit | a staged secret (gitleaks rules) | `sh git/test.sh`: a planted token is refused, a clean commit passes | lefthook 2.2.1, gitleaks 8.30.1 |
| `git/lefthook.example.yml` pre-push | a secret anywhere in the history; a high or critical advisory in the lockfile | the same commands take under half a second each on a small real repository | gitleaks 8.30.1, pnpm 12.10.1 |
| `agent-guard/guard.py` | a command carrying a literal secret; reading or editing `.env`, `.env.*` (not `.env.example`), SSH keys, `.pem`; a force push, including `git -C dir push --force` and `+branch` | `python3 hooks/agent-guard/test_guard.py`: 24 cases. Live runs in Claude Code 2.1.329: in a throwaway project, the Read of `.env` and `git push --force` were blocked with the guard's message; in a real repository whose settings already deny `.env` reads, the Read was refused by those settings first and a `cat` of an `.env` file by the guard | Python 3, Claude Code 2.1.329; Codex 0.164 by payload only |

## Install

**Git** (lefthook): copy the jobs you want from `git/lefthook.example.yml` into your `lefthook.yml`, then `lefthook install`.

**Claude Code**: copy `agent-guard/` to `.claude/hooks/agent-guard/` and merge `claude-code/settings.example.json` into `.claude/settings.json`. A hook in project settings applies only to sessions started in that folder.

**Codex**: copy `agent-guard/` to `.codex/hooks/agent-guard/` and merge `codex/hooks.example.json` into `.codex/hooks.json`. Codex runs a non-managed hook only after you review and trust it with `/hooks`; it records trust against the hook's hash, so an edited hook needs trusting again.

## Limits

- The agent guard fails open: a payload it cannot read passes. It is one layer. The sandbox, deny rules and keeping secrets off the machine are the others.
- It matches literal secret formats and common read commands. A script that opens the file itself (`node -e`, `python -c`) is not caught; only an OS sandbox stops that.
- `git push --no-verify` and `LEFTHOOK=0` skip Git hooks. Run the same checks in CI.
