# Last results: craft-ui

These results predate the anti-slop sweep step added on 2026-11-28; the evals have not been rerun since that change.

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/design --runs 1 --allow-tools Write,Edit`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference | Cost |
|---|---|---|---|---|
| c-settings | 0.71 | 0.29 | +0.43 | $1.24 |

Notes: first run 0.57 against 0.43, with accessibility, tokens and class checks failing; the skill was given an explicit accessibility step, tokens on top of a library and a list of confirmed classes, then rerun. Still failing with the skill: u1, confirming classes against the installed version, which the eval sandbox cannot reach (no network, no installed CSS). The skill fired on its own.
