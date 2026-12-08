# Last results: craft-ui

Run on 2026-11-29 with Claude Code's eval runner (`claude plugin eval plugins/design --case c-settings --runs 2 --allow-tools Write,Edit`), model Claude Opus, two runs per arm, each criterion judged pass or fail by three model votes.

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| c-settings | 2 | 0.79 | 0.43 | +0.36 |

Notes:

- After the method changes of 2026-11-29 (reference grid, directions, system before pages, the look by an agent, one page first), two single runs scored 0.57: U4 (accessibility at build time) and U5 (verification by measurement) failed, because with no browser in the sandbox the answer said what it built but not how each accessibility point was handled nor which commands would measure it. A writing rule now covers the no-browser case; the table shows the runs after it.
- Still failing in every run, with or without the skill: U1, confirming classes against the installed version, which the sandbox cannot reach (no network, no installed CSS).
- The 2026-11-28 run, before these changes: 0.71 against 0.29, one run per arm. The skill fired on its own in every run.

## 2026-11-30, after the research integration

Rerun with Claude Code's eval runner (`--allow-tools Write,Edit,Bash`), model Claude Opus, three votes of the default judge model per criterion. Scores leave out the `skill-fired` indicator.

| Round | Runs | With the skill | Without | Difference |
|---|---|---|---|---|
| New gate lines (screen-reader pass and a try by a person with an access need, each done or "not done") | 3 per arm | 0.62 | 0.43 | +0.19 |
| Plus a gate line asking what the code does for labels, focus, keyboard, targets and contrast | 2, with the skill only | 0.71 | 0.43 (previous round) | +0.28 |

- The first round regressed from 0.79: U4 (accessibility at build time) failed in all three runs. With no browser, the answers wrote focus and keyboard as "not checked" without saying what the code does, which the "not done" wording made easy. The added gate line brought U4 back in one run of two; in the other, the answer described focus after an error but not the visible focus style.
- U1 (classes confirmed against the installed CSS) failed in every run, with and without the skill: the sandbox blocks the CDN and npm, so no run could read Bootstrap's CSS.
- No run could open a browser, so steps 9 and 10 never ran; every answer gave the commands instead.

## 2026-12-08, not rerun

The axe-core check added to step 12 on 2026-12-08 is newer than every result above. The cases were not rerun: the eval sandbox has no browser, so the check cannot run there and the scores would not move.
