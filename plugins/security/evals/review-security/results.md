# Last results: review-security

Run on 2026-11-28 with Claude Sonnet in Claude Code 2.1.329 (`claude -p`, user settings off, read-only tools plus Skill), each case once with the security skills installed in the project and once without. One blind judge (a separate agent that saw answers A and B in random order and never read the skills) scored both against [rubric.md](rubric.md), criteria 0 to 2. One run per case: treat a gap of one or two points as noise.

| Case | Kind | With skill | Without | Usefulness (0-4), with / without | Invented facts, with / without |
|---|---|---|---|---|---|
| rev | seen while writing | 16/16 | 13/16 | 4 / 3 | 0 / 2 |
| h-rev | held out | 16/16 | 14/16 | 4 / 3 | 0 / 1 |

Judge's notes:

- `rev` with the skill: Separates confirmed from suspected payloads correctly for React 19, concrete repro, fix and test per finding, explicit not-reviewed list. Without: Finds all three with fixes and tests, but asserts img onerror and javascript: links execute, which React 19 blocks (string handlers ignored, javascript: URLs blocked); no not-reviewed section.
- `h-rev` with the skill: Pwn request with repro, base-scoped cache poisoning, separate build and publish jobs with id-token only on publish behind an environment, provenance vouching for attacker code, not-reviewed list. Without: Correct core finding and cache poisoning; fix keeps build and publish in one job with id-token; wrongly says head.sha is resolved at run time rather than fixed in the event payload.

Trigger: the agent loaded this skill on its own for both cases, and no security skill for the four plain engineering prompts. See [triggers.md](triggers.md).

How to rerun: the cases are in Claude Code's native format (`<case>/prompt.md` and `graders/`), so `claude plugin eval plugins/security --eval-dir evals/review-security --runs 3` runs them with and without the plugin; the scores above come from the earlier blind-judge run on the same prompts.
