# Last results: dependency-check

Run on 2026-11-28 with Claude Sonnet in Claude Code 2.1.329 (`claude -p`, user settings off, read-only tools plus Skill), each case once with the security skills installed in the project and once without. One blind judge (a separate agent that saw answers A and B in random order and never read the skills) scored both against [rubric.md](rubric.md), criteria 0 to 2. One run per case: treat a gap of one or two points as noise.

| Case | Kind | With skill | Without | Usefulness (0-4), with / without | Invented facts, with / without |
|---|---|---|---|---|---|
| dep | seen while writing | 14/16 | 13/16 | 4 / 4 | 0 / 0 |
| h-dep | held out | 15/16 | 13/16 | 4 / 3 | 0 / 0 |

Judge's notes:

- `dep` with the skill: Same verdict and helper with tests, minute-unit release age, allowBuilds, pnpm config get check, records the decision; no lockfile diff read. Without: Clear no, own 5-line helper, real setting names (uses onlyBuiltDependencies, possibly superseded in pnpm 11); no lockfile diff or decision record.
- `h-dep` with the skill: Ships/decision table, audit --prod check, says the moderate one is the urgent one, override with reason and removal date, date to look again. Without: Correct express 4.21.1 fix and dev-only reasoning; reachability of cookie not judged; aims for zero with time-boxed ignore as fallback.

Trigger: the agent loaded this skill on its own for both cases, and no security skill for the four plain engineering prompts. See [triggers.md](triggers.md).

How to rerun: the cases are in Claude Code's native format (`<case>/prompt.md` and `graders/`), so `claude plugin eval plugins/security --eval-dir evals/dependency-check --runs 3` runs them with and without the plugin; the scores above come from the earlier blind-judge run on the same prompts.
