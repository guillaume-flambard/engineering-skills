# Last results: product-next-step

Run on 2026-11-28 with Claude Sonnet in Claude Code, each case once with the skills installed and once without, user settings off. One blind judge (a separate agent that did not know which answer used the skill) scored both against [rubric.md](rubric.md). Round r0 tested version 0.1 on cases seen while revising; round r1 tested the revised skills on held-out cases. One run per case: treat small gaps as noise. Round r1 ran before the decision log, the gates and the last writing rules were added; the next rerun will score that version.

| Case | Round | With skill | Without | Usefulness (0-4), with / without |
|---|---|---|---|---|
| method | r0 | 14/16 | 9/16 | 3 / 2 |
| h-method | r1 | 14/16 | 9/16 | 3 / 3 |

Trigger: the agent loaded this skill on its own in every case above where it was installed. See [triggers.md](triggers.md).

Note: these results predate the change of 2026-11-28 evening (launch gates in ship-and-learn, a pointer to synthesize-interviews); rerun before relying on them.

## 2026-11-30, after the research integration

Rerun with Claude Code's eval runner (`--allow-tools Write,Edit,Bash`), model Claude Opus, each criterion judged pass or fail by three votes of the default judge model, after the changes listed in the changelog's Unreleased section (research integration of 2026-11-29).

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| h-method | 3 | 0.67 | 0.71 | -0.04 |

The skill does not separate from the baseline on this case with this runner (the rows above come from an earlier, manual scoring and are not comparable). With the skill, the answer asks one round of questions and routes, as designed, and in the run read it sized the process by the cost to verify and undo; the criteria it missed were G4 (concise) in every run, and once each HM3 (a cheap check of the sales commitment) and HM4 (size and riskiest assumption). Without the skill, the answer gives a full plan at once, which these criteria reward as much. The case needs a harder routing decision before the score means anything.
