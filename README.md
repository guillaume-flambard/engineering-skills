# product-engineer-skills

Step-by-step methods for the core product loop of a product engineer, which an AI coding agent can follow and a person can explain: frame the problem, rank the options, shape the solution, test it with people, plan the measure, ship and learn. Early version: the list of what it does not cover yet is under Status.

Each method is an [Agent Skill](https://agentskills.io/specification) (a folder with a `SKILL.md`), so it works in Claude Code, Codex, opencode and any agent that reads the format.

## The order

| # | Skill | You get | It settles |
|---|---|---|---|
| 0 | `product-method` | which step to run next, and how much method a change deserves | where to start |
| 1 | `problem-brief` | the outcome, evidence tagged read / inferred / not verified, one target, a testable problem | which problem, proved by what |
| 2 | `prioritization` | options answered on the four RICE questions without invented numbers, decisions, an appetite | what first, and what would flip the order |
| 3 | `shape-solution` | three options, one pitch bounded by the appetite, the four risks, the riskiest assumption | which solution, and what could kill it |
| 4 | `user-test-protocol` | a 10-minute script for 3 people, a grid, a decision against a criterion written first | do real people get it |
| 5 | `metrics-plan` | one value number, events (page and server apart), guardrails, one hypothesis per feature | how we will know it worked |
| 6 | `ship-and-learn` | vertical slices, a small-group rollout, a readout on a set date, a decision log | did it work, and what next |

Each step writes one short file in your project's `docs/product/` and reads the previous ones. Step 6 loops back to step 1. Small, reversible changes take a short path (brief, shape, ship behind a flag); `product-method` says when.

Every skill has the same parts: inputs, numbered steps with a clear "done when", mistakes and what to do instead, a checklist, a worked example, the next step, and a template in `assets/template.md`.

## Install

```bash
npx skills add guillaume-flambard/product-engineer-skills
```

`skills` is the [Vercel skills CLI](https://github.com/vercel-labs/skills): it copies the skills into `.claude/skills/` for Claude Code and `.agents/skills/` for Codex and opencode. Add `-g` to install for every project, `--skill problem-brief` to take one skill, `-a codex` to pick the agent.

Without the CLI, copy or link the folders of `skills/` into one of those directories.

Then ask your agent "where do I start?" or name a skill: "run problem-brief on this need".

## Where the methods come from

Every rule cites its source in [docs/research.md](docs/research.md): PostHog on what product engineers do, Teresa Torres on continuous discovery, Marty Cagan on the four risks, Rob Fitzpatrick's Mom Test, Nielsen Norman Group on small usability tests, Intercom's RICE, Basecamp's Shape Up, Google's HEART. The repo layout borrows from [mattpocock/skills](https://github.com/mattpocock/skills) (small skills, one step each) and keeps the phase order of the [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) without its personas or runtime.

## What these skills leave to others

| Need | Look at |
|---|---|
| Stress-testing a plan with questions | `grill-me` in mattpocock/skills |
| Turning the pitch into a spec and tickets | `to-spec`, `to-tickets` in mattpocock/skills |
| Large research studies, recruitment, qualitative synthesis | a dedicated UX research skill |
| Interface critique and accessibility | a design review skill |

## Status

Version 0.1. `problem-brief`, `prioritization`, `user-test-protocol` and `metrics-plan` come from a real project (November 2026). `shape-solution` was written from the same project's design notes. `ship-and-learn` has not yet been used on a real launch. Issues and pull requests that bring a real case are welcome.

## License

MIT, see [LICENSE](LICENSE).
