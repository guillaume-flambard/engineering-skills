# Last results: build-3d-explainer

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/design --runs 1 --allow-tools Write,Edit`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference | Cost |
|---|---|---|---|---|
| x-package | 0.86 | 0.43 | +0.43 | $1.79 |

Notes: failed with the skill: x5 (how each section should be checked, without claiming checks not made). The skill fired on its own.
