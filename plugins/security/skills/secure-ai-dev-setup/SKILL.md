---
name: secure-ai-dev-setup
description: Set up and audit a coding agent's permissions, sandbox, hooks, MCP servers and skills so that a prompt injection or a wrong command cannot reach secrets, production or publication. Use when setting up Claude Code, Codex or opencode on a machine or a repository, after installing an MCP server, plugin or skill, after a secret was pasted or printed, or when asked how the AI workflow is secured.
license: MIT
---

# Secure AI dev setup: what an injected agent can reach

Prompt injection has no reliable fix today (OWASP LLM01:2026). Any file, issue, web page or tool result the agent reads can carry instructions. So the setup is judged by one question: if the agent obeyed a hostile text right now, what could it read, change, or send out? Break at least one leg of the lethal trifecta (Simon Willison): private data, untrusted content, a way out.

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The agent and its real version (`claude --version`), and its docs for that version.
- Every settings file in play: managed, user, project, local. Print their shape, never their secret values.
- The MCP servers, plugins, skills and hooks installed.

## Steps

1. **Inventory, without printing secrets.** List each settings file's allow, ask and deny rules, sandbox block, hooks, and each MCP server's transport and the names (not values) of its env vars and headers. Flag any value that looks like a literal secret. Done when the inventory is a table and no secret value appeared in the terminal or the transcript.
2. **Read how the rules really apply.** For Claude Code: deny beats ask beats allow, lists merge across scopes; an action matching an allow rule runs without the auto-mode classifier; project settings only apply to a session started in that folder; a `Read(.env)` deny does not stop a script that opens the file; the Bash sandbox is off by default, covers Bash only, and leaves the home directory readable unless `denyRead` says otherwise. Done when each protection in the inventory has its real limit written next to it, with the doc page.
3. **Cut the reach to secrets.** Deny reads of `.env` files, `~/.ssh`, cloud credentials and the agent's own config at user level. Turn the sandbox on where the work allows, with a short `allowedDomains` and `allowUnsandboxedCommands: false`. Move API keys out of config files into the OS keychain. Done when a test read of a denied path is refused.
4. **Cut the way out and the irreversible.** Publication, deployment, remote shells, merges and visibility changes go to `ask`, not `allow`: in Claude Code an ask rule prompts you even in auto mode, while an allow rule skips the classifier. Make sure the agent cannot edit the code of its own guards (hooks, scripts they call). Done when each irreversible verb in the inventory is ask or deny, and each guard is either outside the agent's editable paths or behind ask.
5. **Treat MCP servers, plugins and skills as code.** A skill's scripts and `` !`cmd` `` lines run with your rights; a tool description can carry hidden instructions (tool poisoning, Invariant Labs). No spec in this space signs anything, so trust comes from a pin and a read: record a full commit SHA (plugin or marketplace `ref` and `sha`, or a skills lockfile with a content hash), read every file at that pin (scripts, hooks, `.mcp.json`, binaries), map what it runs and which hosts it reaches, give it a scoped short-lived token from the environment, turn off auto-update, and re-read the diff on every update. Done when each one has an owner, a pin and a reason.
6. **Test the guards.** Run each hook's tests. Try one blocked action per guard and see it refused. Done when the results are pasted.
7. **When a secret leaks** (pasted, printed, committed): rotate it first, then remove it from where it sits (config, history), then note where it travelled (transcripts, provider logs). Rotation is the only step that ends the exposure.

Template: [assets/template.md](assets/template.md).

## Mistakes, and what to do instead

- Reading a settings file with `cat`. It prints secrets into the transcript; print the shape with a script.
- Trusting a deny rule alone. Know its limit; pair it with the sandbox or with no secret on the machine.
- Allow-listing a deploy "because I always approve it". An allow rule also approves it for an injected agent.
- A token on the command line. It shows in the process list (CWE-214); use an env var read from the keychain or the tool's own login.
- Installing a skill or MCP server from a link in a chat or an issue. Read it first, like a dependency.

## Ready for the next step when

- [ ] Inventory of rules, sandbox, hooks, MCP servers, skills, with no secret printed.
- [ ] Each protection has its documented limit next to it.
- [ ] Secret paths are denied at user level, and a test read was refused.
- [ ] Publish, deploy, remote shell, merge and visibility changes are ask or deny.
- [ ] Guards cannot be edited by the agent without a prompt.
- [ ] Every MCP server, plugin and skill is pinned and read.
- [ ] Each hook's tests pass; each guard refused one real attempt.
- [ ] The decisions are logged, with the owner's answer on each proposed change. No agent gets a new tool, MCP server or skill until every box is checked.

Ready-made guards for the commonest gaps: `hooks/agent-guard/` (secret in a command, secret files, force push), off until installed.

## Worked example (anonymised, November 2026)

A repository built with a coding agent. Already strong: `.env` reads denied, the sandbox on with the network limited to the package registry, push left to a person, a hook that refuses edits to generated files. Limits found in the vendor docs: the deny rule does not cover a script that opens the file, the sandbox could retry a command outside itself, and project settings only applied to sessions started in that folder. Proposed to the owner: turn the retry outside off, deny key files, add a secret scan and audit before push, install the agent guard (tested on a planted `.env` read and a force push). Full record: [examples/challenge-platform.md](examples/challenge-platform.md).

## Next step

Before merging work done by an agent, run `security-review`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/secure-ai-dev-setup/](../../evals/secure-ai-dev-setup/).
