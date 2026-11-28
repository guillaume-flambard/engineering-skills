# Last results: plan-metrics

Run on 2026-11-28 with Claude Sonnet in Claude Code, each case once with the skills installed and once without, user settings off. One blind judge (a separate agent that did not know which answer used the skill) scored both against [rubric.md](rubric.md). Round r0 tested version 0.1 on cases seen while revising; round r1 tested the revised skills on held-out cases. One run per case: treat small gaps as noise. Round r1 ran before the decision log, the gates and the last writing rules were added; the next rerun will score that version.

| Case | Round | With skill | Without | Usefulness (0-4), with / without |
|---|---|---|---|---|
| metrics | r0 | 17/20 | 13/20 | 4 / 3 |
| h-metrics | r1 | 17/18 | 12/18 | 4 / 3 |

Trigger: the agent loaded this skill on its own in every case above where it was installed. See [triggers.md](triggers.md).
