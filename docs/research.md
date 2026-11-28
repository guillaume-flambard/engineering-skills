# Research behind the method

Sources read on 2026-11-28, and what each skill takes from them. A borrowed rule is one a skill applies; a part left out is one we chose not to carry, with the reason.

## What a product engineer does

PostHog describes product engineers as developers who build for real users and who also talk to users, decide what to build, support customers and measure the result, driven by outcomes rather than output ([What is a product engineer](https://posthog.com/product-engineer/what-is-a-product-engineer); [product engineer skills](https://github.com/PostHog/posthog.com/blob/master/contents/product-engineer/skills.md); [product engineer vs product manager](https://posthog.com/blog/product-engineer-vs-product-manager)). They ship good-enough UI themselves and own their analytics: a tracking plan, funnels, session replays. Marty Cagan makes the same point from the other side: engineers used only to code give about half their value ([SVPG, Product fail](https://www.svpg.com/product-fail/)). Teresa Torres puts the tech lead in the "product trio" that runs interviews and assumption tests ([Product Talk, product discovery](https://www.producttalk.org/2021/08/product-discovery/)).

So the method covers the whole loop a product engineer owns, from the outcome to the readout, with one person able to run every step.

## The order, step by step

| Step | Skill | Main sources |
|---|---|---|
| Outcome and problem | `problem-brief` | Torres: the outcome is the root of the [opportunity solution tree](https://www.producttalk.org/opportunity-solution-trees/); Cagan: give teams problems and outcomes, not features ([empowered product teams](https://www.svpg.com/empowered-product-teams/)); NN/g: the [discovery phase](https://www.nngroup.com/articles/discovery-phase/) frames the problem, not the solution; the Mom Test for interviews |
| Ranking | `prioritization` | [RICE](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/), Sean McBride, Intercom; appetite from [Shape Up](https://basecamp.com/shapeup/1.1-chapter-02) |
| Solution | `shape-solution` | Torres: compare several solutions for one target; Shape Up: rough, solved, bounded, with rabbit holes and no-gos; Cagan: the [four big risks](https://www.svpg.com/four-big-risks/) |
| Test with people | `user-test-protocol` | NN/g: [test with about 5 users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/), in small repeated rounds, and [thinking aloud](https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/); Torres: [test the riskiest assumption](https://www.producttalk.org/assumption-testing/) with the smallest test |
| Measure | `metrics-plan` | Google's HEART and goals, signals, metrics ([Rodden et al., CHI 2010](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/)); one value metric as a leading indicator ([Amplitude, North Star](https://amplitude.com/blog/product-north-star-metric)) |
| Ship and learn | `ship-and-learn` | PostHog's [product engineering handbook](https://posthog.com/handbook/engineering/product-engineering): descope, roll out to a few first, check usage, watch replays, answer every piece of feedback; Cagan: [build to learn, then build to earn](https://www.svpg.com/build-to-learn-vs-build-to-earn/) |

## One disagreement, and how the method settles it

PostHog says up-front validation has limited value and that shipping is often the best test, when the work can be descoped. Torres and Cagan want evidence before production code ([discovery vs delivery](https://www.svpg.com/discovery-vs-delivery/)). `shape-solution` settles it per change: cheap and easy to undo goes behind a flag to a small group; uncertain value or a costly build gets a user test first.

## Borrowed and left out, by source

| Source | Borrowed | Left out, and why |
|---|---|---|
| PostHog | the role; descope and small-group rollout; events and replays after shipping; answer every piece of feedback | its product-market-fit stage labels: specific to a company's stage, not needed for one feature |
| Teresa Torres | outcome first; one target opportunity at a time; several solutions; test the riskiest assumption | the full tree diagram and assumption categories as required forms; she says the labels matter less |
| Marty Cagan | the four risks; evidence before production code; engineers in discovery from the start | the split of risks across product manager, designer and engineer: a product engineer holds all four |
| The Mom Test (Rob Fitzpatrick) | talk about their life, not your idea; ask about specific past events; talk less; compliments and "I would" are weak data | the sales and fundraising parts. Read through the [book site](https://www.momtestbook.com/) and a [secondary summary](https://roadmap.one/blog/posts/blog44-6-mom-test/), not the full text |
| Nielsen Norman Group | small rounds of about five users; think-aloud with real tasks and a quiet facilitator | large quantitative studies: out of reach for most product engineers |
| RICE | the four questions; checking the ranked list against judgement | a computed score when the inputs are guesses: the skill answers in words unless every input was read |
| Shape Up | appetite as a time budget; rough, solved, bounded; no-gos | betting tables, six-week cycles, cool-downs: a team process, not a method for one person |
| HEART | goals, then signals, then metrics; not every category every time; metrics do not replace early research | the full five-category dashboard |

## How the repository is built

Two agent frameworks were read as models ([mattpocock/skills](https://github.com/mattpocock/skills) at commit `bbadaa6`, [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) at commit `e435a22`, both MIT).

| Borrowed | Left out |
|---|---|
| Small skills, one step each (Matt Pocock's run from a few lines to about a hundred) | BMAD's personas, menus and roster |
| The order written once, in the README and in a small entry skill (Pocock's `ask-matt` plays that role) | a hub that computes the next step from a ticket tree |
| A "next step" line at the end of every skill | BMAD's template rendering, Python scripts and runtime folder |
| One template per skill, and one output folder in the project (`docs/product/`) | twelve document variants and override files |
| BMAD's idea that the process is sized to the work | autonomous build loops |
| A flat `skills/<name>/` layout, which the [skills CLI](https://github.com/vercel-labs/skills) discovers and installs for Claude Code, Codex and opencode | a plugin marketplace manifest, until someone needs auto-updates |

The format follows the [Agent Skills specification](https://agentskills.io/specification): `name` equal to the folder name, a `description` under 1,024 characters that says what the skill does and when to use it, a body well under 500 lines.

## Not read, or failed

- Google Ventures' HEART article (library.gv.com did not resolve); the CHI paper was read instead.
- PostHog has no "how product engineers work" page (404).
