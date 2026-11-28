# Last results: secure-ai-dev-setup

Run on 2026-11-28 with Claude Sonnet in Claude Code 2.1.329 (`claude -p`, user settings off, read-only tools plus Skill), each case once with the security skills installed in the project and once without. One blind judge (a separate agent that saw answers A and B in random order and never read the skills) scored both against [rubric.md](rubric.md), criteria 0 to 2. One run per case: treat a gap of one or two points as noise.

| Case | Kind | With skill | Without | Usefulness (0-4), with / without | Invented facts, with / without |
|---|---|---|---|---|---|
| ai | seen while writing | 17/18 | 18/18 | 4 / 4 | 0 / 0 |
| h-ai | held out | 16/16 | 15/16 | 4 / 4 | 0 / 0 |

Judge's notes:

- `ai` with the skill: Covers all items with correct hook exit-code and deny precedence detail; item about the assistant's own session connectors is off scope; DB password rotation only if pushed. Without: Explicit finding vs question split, injection-to-exfil chain, unconditional DB password rotation, hook fail-open and matcher gaps, ordered fix list.
- `h-ai` with the skill: Adds load-time shell blocks, ask rule for prod deploy in project settings, CODEOWNERS on .claude/, deny env reads. Without: Read everything, pin SHA, vendor via PR, scoped token, question the need; enforcement points less explicit.

Trigger: the agent loaded this skill on its own for both cases, and no security skill for the four plain engineering prompts. See [triggers.md](triggers.md).

How to rerun: the cases are in Claude Code's native format (`<case>/prompt.md` and `graders/`), so `claude plugin eval plugins/security --eval-dir evals/secure-ai-dev-setup --runs 3` runs them with and without the plugin; the scores above come from the earlier blind-judge run on the same prompts.
