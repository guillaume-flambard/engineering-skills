# Research behind the method

Research done on 2026-11-28 in three parts, with every claim tagged [read], [inferred] or [not verified] and linked to its source:

- [What the role covers](research/role-competencies.md): 25 Product Engineer job postings from 22 companies (2025 to 2026) read in full and coded, plus 14 career ladders, handbooks and reference texts (PostHog, Linear, Monzo, Dropbox, Supabase, Resend, Vercel, Intercom, SVPG, Gergely Orosz, Lenny's Newsletter).
- [Reference methods](research/reference-methods.md): Teresa Torres, Marty Cagan, the Mom Test, Jobs to be Done (three camps), Shape Up, the GV Design Sprint, Kohavi on online experiments, HEART, North Star and activation, Nielsen Norman Group on usability testing.
- [Design, growth and AI features](research/design-growth-ai.md): design work done by the engineer (NN/g, WCAG 2.2, design systems, Vercel's guidelines), growth after launch (activation, retention, replays, flags, feedback loops), and AI features (Anthropic, OpenAI, Hamel Husain, Eugene Yan, Teresa Torres, Microsoft and Google guidelines).

- [Security sources](research/security.md): the sources behind the security family (threat modelling, OWASP lists, supply chain, agent setup, review).

An earlier, shorter reading (PostHog, Torres, Cagan, NN/g, Intercom's RICE, Shape Up, HEART, Amplitude) shaped version 0.1.

## What the role covers, and where each part lives

Counts are out of 25 postings; the full table is in the competencies note.

| Competency | Postings | Covered by |
|---|---|---|
| End-to-end ownership of a user problem | 21 | the whole loop, `product-next-step` |
| Working with PM and design as a peer | 16 | out of scope: a way of working, not a method |
| Autonomy in ambiguity | 13 | `product-next-step` (start from the riskiest unknown) |
| Direct contact with users | 12 | `frame-problem` (interviews), `test-with-users`, `ship-and-learn` (feedback loop) |
| Shaping the problem | 12 | `frame-problem`, `shape-solution` |
| Building LLM or agent features | 12 | `eval-ai-feature` |
| `craft-ui` | WCAG 2.2 AA for contrast, targets and focus. Impeccable's deterministic detector for generated-UI tells (overused faces, decorative grids, line length over 80 characters), run as the anti-slop sweep. |
| UX taste and polish, design decisions | 11, 9 | `shape-solution` (flow, states, copy, accessibility, reuse) |
| Shipping fast in small steps | 11 | `ship-and-learn` (vertical slices, flags) |
| Following up and iterating after launch | 10 | `ship-and-learn` (week-1 and week-4 reviews) |
| Shaping product direction | 9 | partly `rank-options`; company strategy is out of scope |
| Outcome orientation | 8 | `frame-problem` (product outcome), `plan-metrics` |
| Proving AI output quality (evals) | 8 | `eval-ai-feature` |
| Instrumenting and measuring impact | 7 | `plan-metrics` |
| Prototyping | 7 | `shape-solution` (prototype chosen by risk) |
| Prioritisation trade-offs, scoping | 5 | `rank-options`, `shape-solution` |
| Writing specs | 4 | left to spec and ticket skills (see README) |
| Experiments and growth | 2 | `plan-metrics` (reading method, A/B hygiene) |

Out of scope, according to the same sources: company strategy and business viability as a whole, people management, project management and sprint rituals, brand and visual design (the separate Design Engineer role), growth across products (a growth engineer's job).

One finding shapes the writing: postings never name a method (no RICE, no jobs to be done, no A/B tests by name). They describe outcomes: talk to users, shape the problem, ship, follow up. The skills therefore name each method once, for its source, and describe what to do in plain words.

## What each skill borrows

| Skill | Main sources |
|---|---|
| `frame-problem` | Torres: product outcome, story-based interviews, interview snapshot, opportunities and the solution-in-disguise test, one target without judging effort. Fitzpatrick's Mom Test (read through secondary summaries) and commitment. Moesta's switch interview. Shape Up's baseline. |
| `rank-options` | Intercom's RICE questions, answered in words unless every input was read. Torres: effort does not choose the problem. Shape Up: appetite, and no hoarded backlog. |
| `shape-solution` | Torres: compare three options; five kinds of assumption mapped by importance and evidence. Cagan: four risks, prototype chosen by risk. Shape Up: breadboard, rabbit holes, no-gos, pitch. NN/g: flows, empty states, progress, errors, heuristics. WCAG 2.2 AA. PostHog: reuse existing patterns. |
| `test-with-users` | NN/g: five users per round, small repeated rounds, task writing, think-aloud, echo, boomerang and Columbo. Cagan: a reaction to a prototype is not proof of value. |
| `plan-metrics` | HEART and goals, signals, metrics. Amplitude: critical event and usage interval. PostHog and Lenny Rachitsky: activation checked against retention. Kohavi: business and trust guardrails, thousands of units before an A/B test, sample ratio mismatch, peeking, Twyman's law. |
| `ship-and-learn` | PostHog: descope, staged rollout, check usage, replays, close every feedback loop. Shape Up: fixed time and variable scope, baseline, no default extension. Pete Hodgson: flags as inventory with a removal date. |
| `eval-ai-feature` | Anthropic: numeric success criteria. Husain and Shankar: error analysis first, pass/fail judges. Eugene Yan: aligned judges, labels with enough failures. OpenAI: task-specific evals, anti-patterns. Torres: evals as a weekly habit. Microsoft HAX and Google PAIR: design for wrong answers. |

## Methods deliberately left out

- The full five-day design sprint: built for a team of up to seven with a decider. The useful parts (a short map, sketching alone, five interviews in a day) are in the skills.
- Ulwick's quantitative outcome survey: it needs a large sample of respondents.
- Shape Up's six-week cycles, cool-down and betting table: team machinery.
- Lean Analytics stages and North Star input trees: company-level.
- Journey maps: they pay off for services with many touchpoints, rarely for one feature.
- A solo heuristic evaluation as a substitute for testing: NN/g asks for three to five evaluators and says it cannot replace a test; it stays as a self-check.

## How the repository is built

Two agent frameworks were read as models ([mattpocock/skills](https://github.com/mattpocock/skills), [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD), both MIT): small skills, one step each; the order written once, in the README and in an entry skill; a "next step" line in each skill; one template per skill; the process sized to the work. Left out: BMAD's personas, template rendering and runtime, and a hub that computes the next step. The format follows the [Agent Skills specification](https://agentskills.io/specification).

## Known limits of this research

- The Mom Test rules come from secondary summaries; the book itself was not read.
- PostHog's activation article was read through its source on GitHub; some PostHog pages did not render.
- The postings sample leans towards venture-backed SaaS and AI companies; only three are French.
- Each posting was coded by one reader.
