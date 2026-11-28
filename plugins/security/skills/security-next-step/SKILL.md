---
name: security-next-step
description: Entry point and router of the security method. Reads the project's decision log, asks a short round of threat questions with a recommended answer for each (what data, who can call it, does it run code from users, which secrets, which agent tools), then says which security skill to run next (model-threats, vet-dependency, secure-agent-setup, review-security), why, and which gate must pass first. Use before building a feature, when asked "is this secure", "where do I start on security", "what security checks does this need", or for the security workflow as a whole.
license: MIT
---

# Security method: ask, then route

One entry point instead of a team of agents. It reads what exists, asks what it cannot find, and names the next skill with its reason. It does not do the work of the other skills.

## The skills

| Skill | Produces | Settles |
|---|---|---|
| `model-threats` | trust boundaries, threats, a decision and an owner per threat, a test per mitigation | what could go wrong, and what proves it will not |
| `vet-dependency` | the package manager's floor proved, the package questioned, every advisory decided | what may enter the lockfile |
| `secure-agent-setup` | the agent's rules, sandbox, hooks, MCP servers and skills, each with its real limit | what an injected agent could reach |
| `review-security` | a sink search, authorization owners, findings with a reproduction | what this change lets an attacker do |

Every skill reads and appends to one file per project, the **decision log**, `docs/decision-log.md`, the same file and format as the product method (template in [assets/decision-log.md](assets/decision-log.md)). Each skill ends with its gate: "Ready for the next step when".

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- `docs/security/`, the lockfile, the agent settings, and the code the request points to.

## Steps

1. **Read first.** Everything under Inputs. Facts you can look up are your job, never the user's.
2. **Ask one round of questions**, only about what you could not find, at most five, numbered, each with your recommended answer (the style of Matt Pocock's grill-me):

   ```
   Q1. <question>
   Recommended: <answer, and why in one line>
   ```

   The usual frontier: what data the feature reads or stores, and whose; who can call it (anonymous, signed in, admin, another service, an agent); whether it renders content or URLs written by others; whether it runs code that users upload; which secrets it needs and where they live; whether a coding agent or a model gets new tools or access. Ask a question only if its answer changes the route.
3. **Route by the riskiest boundary:**
   - new feature that renders user content, runs user code, touches auth, payments, personal data, or gives an agent a tool: `model-threats` first;
   - a dependency is added, updated or flagged: `vet-dependency`;
   - a new machine, repository, agent, MCP server, plugin or skill, or a secret was exposed: `secure-agent-setup`;
   - a diff is ready to commit or merge: `review-security`.
4. **Check the gate behind you.** No merge of a change that touches auth, user content or user code without its threat model in the log. No new dependency without its dependency check. No agent given a new tool or MCP server without the setup audit. A missing gate sends the user back, with the reason.
5. **Size the process.** A wording or style change with no new data, URL, dependency or permission: a one-line review. Anything that crosses a trust boundary: every gate. A deadline shrinks each step; it does not skip a gate. Say what it puts at risk.
6. **Answer** in a few lines: the next skill, why (the riskiest boundary), the gate it must pass, and the first thing to do. Append the routing decision to the decision log.

## Ready for the next step when

- [ ] The decision log and existing security files were read before any question.
- [ ] Every question asked changes the route, and has a recommended answer.
- [ ] The next skill is named with the boundary it answers.
- [ ] The gate of the previous step was checked, or its absence is the reason for the route.
- [ ] The routing decision is in the decision log.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/security-next-step/](../../evals/security-next-step/).
