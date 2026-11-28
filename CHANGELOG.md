# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html). For a method, a major version changes a skill's gate or its document so that an earlier project's files no longer fit; a minor version adds a skill or a step; a patch fixes wording, an example or an eval.

The version is set in `plugins/product/.claude-plugin/plugin.json`. Claude Code users only get an update when it changes.

## [Unreleased]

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
