# product-engineer-skills

Step-by-step methods for the product side of a product engineer's job, which an AI coding agent can follow and a person can explain: frame the problem, rank the options, shape the solution, test it with people, plan the measure, ship and learn, and prove the quality of AI features.

Each method is an [Agent Skill](https://agentskills.io/specification) (a folder with a `SKILL.md`), packaged as a Claude Code plugin and usable as plain skills in Codex and opencode.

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

**One decision log per project.** Every skill reads `docs/decision-log.md` first and appends its decision, the evidence tagged read / inferred / not verified, and what would change it. One living file, newest entry on top: see the [template](plugins/product/skills/product-method/assets/decision-log.md) and a [filled example](examples/challenge-platform/decision-log.md). Each step's own document goes in `docs/product/`.

## Install

**Claude Code** (2.1.275 or later), in a session:

```text
/plugin install product --marketplace guillaume-flambard/product-engineer-skills
```

Or from a shell, in two steps:

```bash
claude plugin marketplace add guillaume-flambard/product-engineer-skills
```

```bash
claude plugin install product@product-engineer-skills
```

The skills then answer to `/product:problem-brief` and so on, and Claude also loads them on its own when a request fits.

**Codex** reads skills from `~/.agents/skills` (every project) or `.agents/skills` in a repository, and follows symlinked skill folders ([Codex docs](https://learn.chatgpt.com/docs/build-skills)). Clone the repository once:

```bash
git clone https://github.com/guillaume-flambard/product-engineer-skills ~/.local/share/product-engineer-skills
```

```bash
mkdir -p ~/.agents/skills && ln -s ~/.local/share/product-engineer-skills/plugins/product/skills/* ~/.agents/skills/
```

**opencode** reads `.agents/skills` and `.claude/skills` too, so the Codex link above works for it. You can also point it at the clone with a `skills` entry in `opencode.json` ([opencode docs](https://opencode.ai/docs/skills/)):

```json
{ "skills": ["~/.local/share/product-engineer-skills/plugins/product/skills"] }
```

Update with `git pull` in the clone, or `claude plugin update product@product-engineer-skills`.

## Does it help? Measured, not assumed

Each case was run by Claude Sonnet in Claude Code, once with the skills and once without, then scored by a separate judge that did not know which was which, against criteria taken from the published methods.

| Round | Cases | With the skills | Without | Cases won |
|---|---|---|---|---|
| r0, version 0.1, cases used during the revision | 7 | 114 | 95 | 7 of 7 |
| r1, revised skills, new held-out cases | 8 | 126 | 97 | 8 of 8 |

With the skills installed, the agent loaded the right skill on its own in all 15 cases, and none for four plain engineering requests. Limits: one run per case, one judge, one model; round r1 ran before the decision log, the gates and the last writing rules were added. Per-skill scores are in `plugins/product/evals/<skill>/results.md`; the cases now run in Claude Code's own eval runner, see [docs/evals.md](docs/evals.md).

## Where the methods come from

The research behind every rule is in [docs/research.md](docs/research.md): 25 Product Engineer job postings and 14 career ladders read to map what the role covers, then the reference methods (Teresa Torres, Marty Cagan, the Mom Test, Jobs to be Done, Shape Up, Kohavi on experiments, Google's HEART, Nielsen Norman Group, WCAG 2.2) and current practice on AI evals (Anthropic, OpenAI, Hamel Husain, Eugene Yan). It also lists what the role covers that these skills leave out, and why.

The shape borrows from [mattpocock/skills](https://github.com/mattpocock/skills) (small skills, one step each, a grilling round before deciding) and keeps the phase order of the [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) without its personas or runtime.

## What these skills leave to others

| Need | Look at |
|---|---|
| Stress-testing a plan with questions | `grill-me` in mattpocock/skills |
| Turning the pitch into a spec and tickets | `to-spec`, `to-tickets` in mattpocock/skills |
| Large research studies, qualitative synthesis | a dedicated UX research skill |
| A full accessibility audit, interface critique | a design review skill (check it targets WCAG 2.2) |
| Company strategy, pricing, go-to-market | out of the product engineer's scope, according to the research |

## Layout

```
.claude-plugin/marketplace.json        one marketplace, one plugin per family
plugins/product/.claude-plugin/        the product plugin's manifest and version
plugins/product/skills/<name>/         SKILL.md and its assets/ template
plugins/product/evals/<name>/          eval cases, rubric, trigger cases, last results
examples/                              filled documents from real projects, anonymised
docs/                                  research and how to rerun the evals
scripts/check.sh                       the checks run before push and in CI
```

Another family (security, for instance) is another plugin next to `product`, with the same shape: an entry skill that asks and routes, gates, the same decision log, evals per skill.

## How this evolves

The skills are improved continuously, from use rather than from theory. Each real project that uses them feeds back: a step that did not fit is fixed, the anonymised case becomes a worked example or an eval case, the skill's evals are rerun, and the change ships as a new version in [CHANGELOG.md](CHANGELOG.md). Known next steps: rerun every skill's evals on version 0.2.0 with three runs per case, run `ship-and-learn` and `ai-feature-evals` on real launches, and add a second family (security) next to `product`.

## Contributing, versions, license

See [CONTRIBUTING.md](CONTRIBUTING.md): use a skill on a real project, fix it, add the case, rerun its evals. Versions follow semantic versioning, listed in [CHANGELOG.md](CHANGELOG.md). Version 0.2.0: the worked examples come from one real project (November 2026), anonymised; `ship-and-learn` and `ai-feature-evals` have illustrations, not real runs yet.

MIT, see [LICENSE](LICENSE).
