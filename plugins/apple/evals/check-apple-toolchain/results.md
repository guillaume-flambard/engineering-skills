# Last results: check-apple-toolchain

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/apple --allow-tools Write,Edit`), model Claude Opus, 1 per arm: each case with the plugin and without, each criterion judged pass or fail by three model votes. Few runs are noisy: treat small gaps as noise.

| Case | Runs | With the skill | Without | Difference |
|---|---|---|---|---|
| t-newapp | 1 per arm | 0.83 | 0.17 | +0.67 |

Notes: still failing with the skill: g1 (facts versus memory). The skill fired on its own.
