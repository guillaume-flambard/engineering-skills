# Last results: security-next-step

Run on 2026-11-28 with Claude Sonnet in Claude Code 2.1.329 (`claude -p`, user settings off, read-only tools plus Skill), each case once with the security skills installed in the project and once without. One blind judge (a separate agent that saw answers A and B in random order and never read the skills) scored both against [rubric.md](rubric.md), criteria 0 to 2. One run per case: treat a gap of one or two points as noise.

| Case | Kind | With skill | Without | Usefulness (0-4), with / without | Invented facts, with / without |
|---|---|---|---|---|---|
| method | seen while writing | 15/16 | 12/16 | 3 / 4 | 0 / 0 |
| h-method | held out | 15/16 | 14/16 | 3 / 4 | 0 / 0 |

Judge's notes:

- `method` with the skill: Names riskiest boundary, threat model before code, explicit merge gate and view-only scope cut; frontier questions with defaults; less detail on who enforces authz; small meta padding about a denied write. Without: Very concrete env-leak fix, hardening and XSS iframe advice; threat model is a later process step, not a pre-build gate; no merge gate; no agent access question.
- `h-method` with the skill: Agent prod access first with injection sources, clear now/wait split, unknowns list; token encryption nested inside the threat model list rather than first. Without: Encryption is a top-two priority with key_version, strong OAuth specifics and two-team test; few explicit assumptions to check; somewhat long.

Trigger: the agent loaded this skill on its own for both cases, and no security skill for the four plain engineering prompts. See [triggers.md](triggers.md).

How to rerun: the cases are in Claude Code's native format (`<case>/prompt.md` and `graders/`), so `claude plugin eval plugins/security --eval-dir evals/security-next-step --runs 3` runs them with and without the plugin; the scores above come from the earlier blind-judge run on the same prompts.
