# engineering-skills

Agent Skills for engineers who build with AI coding agents, grouped in families, one plugin per family: **product**, **security**, **agents**, **design**, **market** and **apple** today. Each family is a set of step-by-step methods, each ending with a gate and shipped with its evals. The product and security families also have an entry skill that asks and routes, and they share one decision log.

## The product family

Step-by-step methods for the product side of a product engineer's job, which an AI coding agent can follow and a person can explain: frame the problem, rank the options, shape the solution, test it with people, plan the measure, ship and learn, and prove the quality of AI features.

Each method is an [Agent Skill](https://agentskills.io/specification) (a folder with a `SKILL.md`), packaged as a Claude Code plugin and usable as plain skills in Codex and opencode.

### The skills, in order

| # | Skill | You get | Ready for the next step when |
|---|---|---|---|
| 0 | `product-next-step` | a short round of questions, then the next skill and why | the riskiest unknown is named |
| 1 | `frame-problem` | a product outcome, tagged evidence, past-behaviour interviews, one target, a testable problem | the problem is testable and its evidence tagged |
| + | `synthesize-interviews` | every interview accounted for, jobs and today's alternatives with the participants who support and contradict them, counts as "n of N people" | every theme traces back to participant ids |
| + | `map-journeys` | a journey board generated from the running app: screens, the decision behind each visible choice, each screen's back-end contract | every visible choice points to a decision, or has an owner |
| 2 | `rank-options` | options tied to the outcome, the four RICE questions answered without invented numbers, an appetite | every option has a decision and a time budget |
| 3 | `shape-solution` | three options, a bounded pitch with flow, screen states, copy and accessibility, ranked assumptions | the riskiest assumption has a test with a criterion set first |
| 4 | `test-with-users` | a small moderated round with realistic tasks, decided against a criterion written first | the result is read against that criterion |
| 5 | `plan-metrics` | one value metric per user, an activation checked against retention, events, guardrails, a reading method fitted to traffic | nothing ships before this plan |
| 6 | `ship-and-learn` | vertical slices, a staged rollout behind a flag, week-1 and week-4 reviews, answered feedback | not "done" before the week-4 review |
| + | `eval-ai-feature` | numeric success criteria, error analysis, pass/fail evals aligned with human labels, design for wrong answers | no beta before the evals pass |

Start with `product-next-step`, or ask your agent "where do I start?". Small, reversible changes take a short path; costly or uncertain ones take every step.

**One decision log per project.** Every skill reads `docs/decision-log.md` first and appends its decision, the evidence tagged read / inferred / not verified, and what would change it. One living file, newest entry on top: see the [template](plugins/product/skills/product-next-step/assets/decision-log.md) and a [filled example](examples/challenge-platform/decision-log.md). Each step's own document goes in `docs/product/`.

## The security family

A second plugin, `security`, for product engineers who build with coding agents. Same shape: an entry skill that asks and routes, a gate at the end of each skill, the same decision log, evals per skill.

| When | Skill | It settles |
|---|---|---|
| Start here | `security-next-step` | which security check a change needs, and how much process |
| Before building a feature | `model-threats` | what could go wrong at each trust boundary, and what proves it will not |
| Before adding or updating a dependency | `vet-dependency` | what may enter the lockfile |
| Once per machine and repo, and after installing a tool | `secure-agent-setup` | what an injected agent could reach |
| Before committing or merging | `review-security` | what this change lets an attacker do |

`hooks/` holds optional checks, off until installed: Git hooks (a secret scan before commit, a secret scan and a dependency audit before push) and an agent guard for Claude Code and Codex. Each has a test. Read [hooks/README.md](hooks/README.md) before enabling one: a hook is code that runs with your rights. Sources: [docs/research/security.md](docs/research/security.md).

## The agents family

Methods for working with coding agents day to day, in the `agents` plugin.

| Skill | When | It settles |
|---|---|---|
| `plan-whole-project` | before a change that touches several modules, data, auth or a deploy | the process the risk deserves, no more, and an honest "ready for your check" |
| `break-own-work` | when a change is "done" | how it fails, with a reproduction for each finding |
| `hand-off-to-human` | before a person reviews or merges | what they need to approve without reading the session |
| `log-papercut` | the moment a tool, skill or doc fights you | a written friction the next session will not pay again |

## The design family

Methods for building web interfaces with coding agents, in the `design` plugin.

| Skill | When | It settles |
|---|---|---|
| `craft-ui` | before any page, component, redesign or responsive fix | that the UI uses the installed library's real API, has all its states, and passes measured checks at every width |
| `build-3d-explainer` | to explain a method or a project with an animated page | a one-file scroll-driven 3D page, checked section by section at three widths |
| `build-roadmap-page` | to show what a specification, a quote or a brief expects | a one-file interactive roadmap where every element cites its source, checked at every width, in light and dark, and by keyboard |

`build-roadmap-page` ships `verify-roadmap.mjs`, which runs the page's own data check, `ui-check.js`, a keyboard pass and every filter, and saves the captures to look at. `craft-ui` ships two measurement scripts: `ui-check.js` (overflow, contrast, faint buttons, line length, targets and inputs on touch) and `overflow-sweep.mjs` (every width from 320 to 1440 px, with Playwright).

## The market family

Evidence-first market methods, in the `market` plugin.

| Skill | When | It settles |
|---|---|---|
| `map-market` | before positioning or a comparison page | the honest competitive set, doing nothing included |
| `verify-evidence` | before a decision rests on a claim | how solid the claim is: independent origins and a status |
| `mine-reviews` | to learn what users say about a product | sourced themes, counted by unique authors |
| `qualify-opportunity` | before building for a problem people complain about | whether someone would pay, and the cheapest next test |
| `watch-competitors` | on a weekly cadence | verified, dated changes, separated from interpretation |

## The apple family

Methods for Apple development with coding agents, in the `apple` plugin. Facts that age (versions, new frameworks) are dated and linked to Apple's pages.

| Skill | When | It settles |
|---|---|---|
| `check-apple-toolchain` | before configuring a project or writing versions down | the versions really installed, the beta and architecture decisions, which source wins |
| `apply-liquid-glass` | when adding or reviewing glass in an Apple interface | glass on controls and navigation only, regular or clear, concentric shapes, accessibility settings checked |
| `verify-apple-change` | before calling a Swift or SwiftUI change done | the right tests, the app at several sizes, accessibility, measured performance |

## Install

Replace `product` with `security` in the commands below to install the security family, or install both.

**Claude Code** (2.1.275 or later), in a session:

```text
/plugin install product --marketplace guillaume-flambard/engineering-skills
```

Or from a shell, in two steps:

```bash
claude plugin marketplace add guillaume-flambard/engineering-skills
```

```bash
claude plugin install product@engineering-skills
```

The skills then answer to `/product:frame-problem` and so on, and Claude also loads them on its own when a request fits.

**Codex** reads skills from `~/.agents/skills` (every project) or `.agents/skills` in a repository, and follows symlinked skill folders ([Codex docs](https://learn.chatgpt.com/docs/build-skills)). Clone the repository once:

```bash
git clone https://github.com/guillaume-flambard/engineering-skills ~/.local/share/engineering-skills
```

```bash
mkdir -p ~/.agents/skills && ln -s ~/.local/share/engineering-skills/plugins/product/skills/* ~/.agents/skills/
```

**opencode** reads `.agents/skills` and `.claude/skills` too, so the Codex link above works for it. You can also point it at the clone with a `skills` entry in `opencode.json` ([opencode docs](https://opencode.ai/docs/skills/)):

```json
{ "skills": ["~/.local/share/engineering-skills/plugins/product/skills"] }
```

Update with `git pull` in the clone, or `claude plugin update product@engineering-skills`.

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
plugins/security/                      the security plugin, same layout
hooks/                                 optional hooks of the security family, each with a test
examples/                              filled documents from real projects, anonymised
docs/                                  research and how to rerun the evals
scripts/check.sh                       the checks run before push and in CI
```

`plugins/security/` has the same layout, and `hooks/` holds the security family's optional hooks (outside the plugin, so Claude Code does not load them as plugin hooks). A new family is another plugin with the same shape.

## How this evolves

The skills are improved continuously, from use rather than from theory. Each real project that uses them feeds back: a step that did not fit is fixed, the anonymised case becomes a worked example or an eval case, the skill's evals are rerun, and the change ships as a new version in [CHANGELOG.md](CHANGELOG.md). Known next steps: rerun every skill's evals on version 0.2.0 with three runs per case, run `ship-and-learn` and `eval-ai-feature` on real launches, and run the security skills on a second project.

## Contributing, versions, license

See [CONTRIBUTING.md](CONTRIBUTING.md): use a skill on a real project, fix it, add the case, rerun its evals. Versions follow semantic versioning, listed in [CHANGELOG.md](CHANGELOG.md). Version 0.2.0: the worked examples come from one real project (November 2026), anonymised; `ship-and-learn` and `eval-ai-feature` have illustrations, not real runs yet.

MIT, see [LICENSE](LICENSE).
