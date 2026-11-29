# Last results: shape-solution

Run on 2026-11-28 with Claude Sonnet in Claude Code, each case once with the skills installed and once without, user settings off. One blind judge (a separate agent that did not know which answer used the skill) scored both against [rubric.md](rubric.md). Round r0 tested version 0.1 on cases seen while revising; round r1 tested the revised skills on held-out cases. One run per case: treat small gaps as noise. Round r1 ran before the decision log, the gates and the last writing rules were added; the next rerun will score that version.

| Case | Round | With skill | Without | Usefulness (0-4), with / without |
|---|---|---|---|---|
| shape | r0 | 16/20 | 15/20 | 3 / 3 |
| h-shape | r1 | 17/18 | 13/18 | 4 / 3 |

Trigger: the agent loaded this skill on its own in every case above where it was installed. See [triggers.md](triggers.md).

## 2026-11-29, eval runner

Rerun after the option card was added (thesis, who it serves, cost, what it gives up, weaknesses), with Claude Code's eval runner (`--runs 1 --allow-tools Write,Edit`), model Claude Opus, each criterion judged pass or fail by three model votes.

| Case | With the skill | Without | Difference |
|---|---|---|---|
| h-shape | 0.78 | 0.56 | +0.22 |

Failing with the skill: HS5 (success measured on the case's baseline, with a threshold) and G4 (concise enough), which also fails without the skill. The skill fired on its own.

## 2026-11-30, after the research integration

Rerun with Claude Code's eval runner (`--allow-tools Write,Edit,Bash`), model Claude Opus, each criterion judged pass or fail by three votes of the default judge model, after the changes listed in the changelog's Unreleased section (research integration of 2026-11-29).

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| h-shape | 1 | 0.89 | 0.56 | +0.33 |

Failing with the skill: G4 (concise enough), which also fails without it. HS5, which failed on 2026-11-29, passed. The skill fired on its own.
