# Last results: craft-ui

Run on 2026-11-29 with Claude Code's eval runner (`claude plugin eval plugins/design --case c-settings --runs 2 --allow-tools Write,Edit`), model Claude Opus, two runs per arm, each criterion judged pass or fail by three model votes.

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| c-settings | 2 | 0.79 | 0.43 | +0.36 |

Notes:

- After the method changes of 2026-11-29 (reference grid, directions, system before pages, the look by an agent, one page first), two single runs scored 0.57: U4 (accessibility at build time) and U5 (verification by measurement) failed, because with no browser in the sandbox the answer said what it built but not how each accessibility point was handled nor which commands would measure it. A writing rule now covers the no-browser case; the table shows the runs after it.
- Still failing in every run, with or without the skill: U1, confirming classes against the installed version, which the sandbox cannot reach (no network, no installed CSS).
- The 2026-11-28 run, before these changes: 0.71 against 0.29, one run per arm. The skill fired on its own in every run.
