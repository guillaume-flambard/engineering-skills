# Last results: mine-reviews

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/market --runs 1 --allow-tools Write,Edit`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference |
|---|---|---|---|
| m-pm-tool | 1.00 | 1.00 | 0.00 |

Notes: the case is too easy: the run without the skill also passed every criterion, so it does not show whether the skill helps; a harder case is needed (more reviews, hidden duplicates, a sample that invites extrapolation). The skill fired on its own.
