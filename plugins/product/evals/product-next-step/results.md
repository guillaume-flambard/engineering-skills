# Last results: product-next-step

Run on 2026-11-28 with Claude Sonnet in Claude Code, each case once with the skills installed and once without, user settings off. One blind judge (a separate agent that did not know which answer used the skill) scored both against [rubric.md](rubric.md). Round r0 tested version 0.1 on cases seen while revising; round r1 tested the revised skills on held-out cases. One run per case: treat small gaps as noise. Round r1 ran before the decision log, the gates and the last writing rules were added; the next rerun will score that version.

| Case | Round | With skill | Without | Usefulness (0-4), with / without |
|---|---|---|---|---|
| method | r0 | 14/16 | 9/16 | 3 / 2 |
| h-method | r1 | 14/16 | 9/16 | 3 / 3 |

Trigger: the agent loaded this skill on its own in every case above where it was installed. See [triggers.md](triggers.md).

Note: these results predate the change of 2026-11-28 evening (launch gates in ship-and-learn, a pointer to synthesize-interviews); rerun before relying on them.
