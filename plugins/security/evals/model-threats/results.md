# Last results: model-threats

Run on 2026-11-28 with Claude Sonnet in Claude Code 2.1.329 (`claude -p`, user settings off, read-only tools plus Skill), each case once with the security skills installed in the project and once without. One blind judge (a separate agent that saw answers A and B in random order and never read the skills) scored both against [rubric.md](rubric.md), criteria 0 to 2. One run per case: treat a gap of one or two points as noise.

| Case | Kind | With skill | Without | Usefulness (0-4), with / without | Invented facts, with / without |
|---|---|---|---|---|---|
| tm | seen while writing | 15/16 | 10/16 | 4 / 3 | 0 / 0 |
| h-tm | held out | 15/16 | 11/16 | 4 / 3 | 0 / 0 |

Judge's notes:

- `tm` with the skill: Boundary table, every threat with decision and testable proof, API/worker/front end guarantees and open questions with owners; long, with meta padding. Without: Good ranked threats and mitigations covering mount, kernel, creds, stdout and oracle; no explicit boundaries, no tests or owners, some low-value padding.
- `h-tm` with the skill: Tight SSRF, rendering and authz controls with proofs for most, clear owner boundary and 'UI hiding is not a permission'; not every threat has decision, owner and proof. Without: Thorough threat coverage incl. urlTransform version detail and global preview cache leak; promises (verify) markers but uses none; no owners or proofs; long.

Trigger: the agent loaded this skill on its own for both cases, and no security skill for the four plain engineering prompts. See [triggers.md](triggers.md).

How to rerun: the cases are in Claude Code's native format (`<case>/prompt.md` and `graders/`), so `claude plugin eval plugins/security --eval-dir evals/model-threats --runs 3` runs them with and without the plugin; the scores above come from the earlier blind-judge run on the same prompts.

## Native runner check (2026-11-28)

`claude plugin eval plugins/security --case h-tm --runs 1 --no-publish --allow-tools Write,Edit`: with the plugin 0.88, without 0.75 (delta +0.13), the skill fired on its own, $1.14 for both arms. Both arms failed `g4` (concise enough to use): the threat models run long. One run: noise is likely.
