# product-engineer-skills

Step-by-step methods for the product side of a product engineer's job, which an AI coding agent can follow and a person can explain: frame the problem, rank the options, shape the solution, test it with people, plan the measure, ship and learn, and prove the quality of AI features.

Each method is an [Agent Skill](https://agentskills.io/specification) (a folder with a `SKILL.md`), so it works in Claude Code, Codex, opencode and any agent that reads the format.

## The skills, in order

| # | Skill | You get | Ready for the next step when |
|---|---|---|---|
| 0 | `product-method` | a short round of questions, then the next skill and why | the riskiest unknown is named |
| 1 | `problem-brief` | a product outcome, tagged evidence, past-behaviour interviews, one target, a testable problem | the problem is testable and its evidence tagged |
| 2 | `prioritization` | options tied to the outcome, the four RICE questions answered without invented numbers, an appetite | every option has a decision and a time budget |
| 3 | `shape-solution` | three options, a bounded pitch with flow, screen states, copy and accessibility, ranked assumptions | the riskiest assumption has a test with a criterion set first |
| 4 | `user-test-protocol` | a small moderated round with realistic tasks, decided against a criterion written first | the result is read against that criterion |
| 5 | `metrics-plan` | one value metric per user, an activation checked against retention, events, guardrails, a reading method fitted to traffic | nothing ships before this plan |
| 6 | `ship-and-learn` | vertical slices, a staged rollout behind a flag, week-1 and week-4 reviews, answered feedback | not "done" before the week-4 review |
| + | `ai-feature-evals` | numeric success criteria, error analysis, pass/fail evals aligned with human labels, design for wrong answers | no beta before the evals pass |

Start with `product-method`, or ask your agent "where do I start?". Small, reversible changes take a short path; costly or uncertain ones take every step.

**One decision log per project.** Every skill reads `docs/product/decision-log.md` first and appends its decision, the evidence tagged read / inferred / not verified, and what would change it. One living file, newest entry on top ([template](skills/product-method/assets/decision-log.md)). Each step's own document goes in `docs/product/` too.

Every skill has the same parts: inputs, numbered steps with a clear "done when", how to write the document, mistakes and what to do instead, the gate "ready for the next step when", a worked example, the next step, a template in `assets/` and its evals in `evals/`.

## Does it help? Measured, not assumed

Each case was run twice by Claude Sonnet in Claude Code, once with the skills and once without, then scored by a separate judge that did not know which was which, against criteria taken from the published methods. Details and per-skill scores are in each `skills/<name>/evals/results.md`; how to rerun is in [docs/evals.md](docs/evals.md).

| Round | Cases | With the skills | Without | Cases won |
|---|---|---|---|---|
| r0, version 0.1, cases used during the revision | 7 | 114 | 95 | 7 of 7 |
| r1, revised skills, new held-out cases | 8 | 126 | 97 | 8 of 8 |

Triggers: with the skills installed, the agent loaded the right skill on its own in all 15 cases, and loaded none for four plain engineering requests (a type error, a migration, a regex, a CI cache).

Limits: one run per case, one judge, one model. Round r1 ran before the decision log, the gates and the last writing rules were added.

## Install

```bash
npx skills add guillaume-flambard/product-engineer-skills
```

`skills` is the [Vercel skills CLI](https://github.com/vercel-labs/skills): it copies the skills into `.claude/skills/` for Claude Code and `.agents/skills/` for Codex and opencode. Add `-g` to install for every project, `--skill problem-brief` to take one skill, `-a codex` to pick the agent. Without the CLI, copy or link the folders of `skills/` into one of those directories.

## Where the methods come from

The research behind every rule is in [docs/research.md](docs/research.md): 25 Product Engineer job postings and 14 career ladders read to map what the role covers, then the reference methods (Teresa Torres, Marty Cagan, the Mom Test, Jobs to be Done, Shape Up, Kohavi on experiments, Google's HEART, Nielsen Norman Group, WCAG 2.2) and the current practice on AI evals (Anthropic, OpenAI, Hamel Husain, Eugene Yan). It also lists what the role covers that these skills leave out, and why.

The layout borrows from [mattpocock/skills](https://github.com/mattpocock/skills) (small skills, one step each, a grilling round before deciding) and keeps the phase order of the [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) without its personas or runtime.

## What these skills leave to others

| Need | Look at |
|---|---|
| Stress-testing a plan with questions | `grill-me` in mattpocock/skills |
| Turning the pitch into a spec and tickets | `to-spec`, `to-tickets` in mattpocock/skills |
| Large research studies, qualitative synthesis | a dedicated UX research skill |
| A full accessibility audit, interface critique | a design review skill (check it targets WCAG 2.2) |
| Company strategy, pricing, go-to-market | out of the product engineer's scope, according to the research |

## Layout, and room for other families

```
skills/<name>/SKILL.md      the method
skills/<name>/assets/       the document template
skills/<name>/evals/        trigger cases, quality cases, rubric, last results
docs/research.md            sources and coverage
docs/evals.md               how to rerun the evals
```

A second family (security, for instance) can live in the same repository with the same shape: an entry skill that asks and routes, gates at the end of each skill, the same decision log, and evals per skill. When it arrives, the skills may move to `skills/product/` and `skills/<family>/`, which the skills CLI still discovers.

## Status

Version 0.2. The worked examples come from one real project (November 2026), anonymised; `ship-and-learn` and `ai-feature-evals` have illustrations, not real runs yet. Issues and pull requests that bring a real case or a failing eval are welcome.

## License

MIT, see [LICENSE](LICENSE).
