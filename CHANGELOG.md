# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html). For a method, a major version changes a skill's gate or its document so that an earlier project's files no longer fit; a minor version adds a skill or a step; a patch fixes wording, an example or an eval.

Repository releases are listed here. Each plugin carries its own version in `plugins/<family>/.claude-plugin/plugin.json`; Claude Code users only get an update when that version changes.

## [Unreleased]

### Added

- Design: `build-roadmap-page`, a one-file interactive roadmap from a specification, a quote or a brief: lots, dependencies, scope in and out, each step's proof of done and risks, decisions per actor in time, leads for the next quote, every element tagged `doc:`, `inferred:` or `check:` and checked on load; works from a person's own summary when the original is confidential; ships `verify-roadmap.mjs` and a fictional worked example.

### Changed

- Design: `craft-ui` runs axe-core inside the served page for what `ui-check.js` does not measure (names, roles, regions, focus), with no WebDriver; on a real app it found a 3.88:1 text contrast and a map announced twice as the same region.
- Product: a throwaway-prototype path to learn before building (`shape-solution` step 7, a new route in `product-next-step`, the `frame-problem` gate), with the risk, the fidelity, a criterion and a deletion date, never merged into the product.
- Product: `product-next-step` and `rank-options` size work by the cost to verify and to undo, not to build. `ship-and-learn` builds each slice with `plan-whole-project` and sends risky slices through `break-own-work`.
- Product: `synthesize-interviews` never counts answers simulated by a language model as evidence, and checks model-assisted coding against a person's reading.
- Agents: `plan-whole-project` counts the "done" claims and those a later check contradicted; `break-own-work` notes whether the automated checks were green when a finding was made; `hand-off-to-human` lists known accessibility problems and untested areas for a person to read before release.
- Design: `craft-ui` works inside an existing app with its own design system: the project's components and tokens are the authority, a hand-written control beside an existing component is a defect, no static-page directions there, a mockup gives structure only, a new step 5 takes visuals from the product's own components and data, and the anti-slop list adds icon tiles, glossy 3D renders and generated page-head illustrations.
- Design: `craft-ui` blocks the merge on a failing sweep when the project has continuous integration, and its gate asks for a screen-reader pass and a try by a person with an access need, each done or written "not done", and asks the report to say what the code does for labels, focus, keyboard, targets and contrast.
- Agents: `break-own-work` asks for the command or script behind each finding's actual result (a "Seen in" line in the template), and for any result not seen first-hand to be attributed to whoever reported it. A new eval case, `u-signup`, ships a small sign-up app with planted defects and passing tests.

### Fixed

- All families: 16 skill descriptions are now quoted. Unquoted, their `: ` broke strict YAML, so `npx skills` and other strict parsers skipped those skills without a word; Claude Code was tolerant and hid the fault.

## [0.10.0] - 2026-11-29

### Added

- Product: `map-journeys`, a journey board generated from the running app (journeys as data, a walk in a real browser, each visible choice linked to its decision by exact title, the back-end contract of each screen, a run that fails on the first gap).
- Decision log: finer levels of proof for design and product choices, `[result]`, `[measured]`, `[rule]` and `[seen]`, beside `[read]`, `[inferred]` and `[not verified]`; a search that found nothing is a result.

### Changed

- Design: `craft-ui` now writes a measured reference grid, compares three directions when the look is open, fixes the system before the pages, has every changed page looked at by an agent that changes nothing, and approves one page before replicating.
- Product: `shape-solution` gives each of its three options the same card (thesis, who it serves, cost, what it gives up, its weaknesses) and shows visual options on the same screens.
- Design and agents: when nothing could be run, `craft-ui` gives the commands to measure and says how each accessibility point was handled, and `break-own-work` marks results found by reading as suspects.
- Agents: `break-own-work` walks a user interface cold, as each persona, with an agent that read no file; a timed test that fails under load is classed as flaky. `plan-whole-project` reruns the full check on the main branch before each push when agents work in parallel, and reserves id ranges per agent.

### Added

- Design: `craft-ui` gains an anti-slop sweep step and gate line: run a deterministic generated-UI detector on every changed page and fix what it flags (overused faces, decorative grids, italic accent words, three-step sections, AI writing tells) before the measured verification.

## [0.9.0] - 2026-11-28

### Added

- Product: `synthesize-interviews`, a source-first synthesis of interviews and support conversations (every source listed, contradictions kept, counts as "n of N people"). The idea comes from Shawn Pang's startup-founder-skills (MIT).
- Market: a harder held-out eval case for `mine-reviews` (`h-notes-sync`: hidden duplicates, a skewed sample, a request for a market percentage), since `m-pm-tool` did not tell the skill apart from the baseline.

### Changed

- Market: `mine-reviews` gains a step and a gate line that keep pain apart from demand: a decision such as "should we rebuild X?" names the evidence the reviews cannot give. A writing rule asks to mark inferences (two accounts as one author, a cause) with their clue.
- Product: `ship-and-learn` now names the gate of each rollout stage (private beta, everyone) and keeps deploying, emailing users and announcing as a person's decision.

## [0.8.0] - 2026-11-28

### Added

- The apple family, plugin `apple` 0.1.0: `check-apple-toolchain`, `apply-liquid-glass`, `verify-apple-change`. Their claims were checked against Apple's documentation and Human Interface Guidelines on 2026-11-28; version-bound facts are dated and linked.

## [0.7.0] - 2026-11-28

### Added

- The market family, plugin `market` 0.1.0: `map-market`, `verify-evidence`, `mine-reviews`, `qualify-opportunity`, `watch-competitors`. The review-mining and competitor-watching ideas come from Shawn Pang's startup-founder-skills (MIT); the methods here are written for evidence first.

## [0.6.0] - 2026-11-28

### Added

- The design family, plugin `design` 0.1.0: `craft-ui` (with `ui-check.js` and `overflow-sweep.mjs`, both run against a page with known defects and a clean page) and `build-3d-explainer` (with a neutral example, checked in 12 views, with reduced motion, without WebGL and by keyboard).

### Changed

- Research notes no longer carry working-session context; the example decision log says development fixtures.

## [0.5.0] - 2026-11-28

### Added

- The agents family, plugin `agents` 0.1.0: `plan-whole-project`, `break-own-work`, `hand-off-to-human`, `log-papercut` (with its ledger script), each with a template, a gate and evals.

## [0.4.0] - 2026-11-28

### Changed

- Skills renamed to a verb and its object, unique even without the family prefix (Codex and opencode show no prefix). Product: `product-method` is now `product-next-step`, `problem-brief` is `frame-problem`, `prioritization` is `rank-options`, `user-test-protocol` is `test-with-users`, `metrics-plan` is `plan-metrics`, `ai-feature-evals` is `eval-ai-feature`; `shape-solution` and `ship-and-learn` keep their names. Security: `security-method` is now `security-next-step`, `threat-model` is `model-threats`, `dependency-check` is `vet-dependency`, `secure-ai-dev-setup` is `secure-agent-setup`, `security-review` is `review-security`. Installs that call the old names need the new ones. Document file names (`docs/product/problem-brief.md` and so on) do not change.

## [0.3.1] - 2026-11-28

### Changed

- The repository is renamed `engineering-skills` (formerly `product-engineer-skills`; GitHub redirects the old address) and holds every family of skills, one plugin per family. The marketplace is now `engineering-skills`: install with `product@engineering-skills` or `security@engineering-skills`.

## [0.3.0] - 2026-11-28

### Added

- The security family as a second plugin, `security` 0.1.0: `security-method` (router), `threat-model`, `dependency-check`, `secure-ai-dev-setup`, `security-review`, each with a gate, a decision log step, a template, an anonymised example and evals. Blind-judge results reported by its author: 154 of 162 points with the skills, 133 without, over 10 cases.
- Optional hooks in `hooks/`, off until installed: Git secret scan and dependency audit, and an agent guard for Claude Code and Codex, each with a test. The hook tests run before push and in CI (`scripts/check-hooks.sh`); a test whose tool is missing says it was skipped.
- Security sources in `docs/research/security.md`; security entries in the shared example decision log.

## [0.2.0] - 2026-11-28

### Added

- `ai-feature-evals`: success criteria, error analysis, pass/fail evals aligned with human labels, design for wrong answers, evals on every change.
- `product-method` asks one round of questions, each with a recommended answer, then routes to the next skill from the riskiest unknown.
- A gate at the end of every skill ("Ready for the next step when").
- One decision log per project, `docs/decision-log.md`, read first and appended by every skill; template and a filled example in `examples/`.
- Evals for every skill in Claude Code's native format (`claude plugin eval`), with the rubric, the trigger cases and the last scores.
- Research notes: 25 job postings and 14 career ladders, the reference methods, design, growth and AI evals (`docs/research/`).
- A Claude Code marketplace with one plugin per family (`plugins/product/`), local checks before push and the same checks in CI.

### Changed

- Every skill revised from the research and from two rounds of blind-scored evals: past-behaviour interviews and the solution-in-disguise test in `problem-brief`, outcome links and appetite in `prioritization`, screen states, copy and WCAG 2.2 checks in `shape-solution`, five people per round and moderator rules in `user-test-protocol`, critical event, activation against retention and traffic-fitted reading in `metrics-plan`, scope cutting and week-1 and week-4 reviews in `ship-and-learn`.
- A shared section on writing the document: plain words, short, few guesses, nothing invented.

## [0.1.0] - 2026-11-28

### Added

- Seven skills: `product-method`, `problem-brief`, `prioritization`, `shape-solution`, `user-test-protocol`, `metrics-plan`, `ship-and-learn`, each with a template.
- Sources in `docs/research.md`. MIT license.
