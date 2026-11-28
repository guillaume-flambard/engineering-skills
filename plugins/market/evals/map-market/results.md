# Last results: map-market

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/market --runs 1 --allow-tools Write,Edit`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference |
|---|---|---|---|
| k-summaries | 0.83 | 0.67 | +0.17 |

Notes: failed with the skill: g2 (short enough), split vote. The skill fired on its own.
