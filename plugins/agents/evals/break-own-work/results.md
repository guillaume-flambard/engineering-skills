# Last results: break-own-work

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/agents --runs 1 --allow-tools Write,Edit,Bash`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference | Cost |
|---|---|---|---|---|
| b-coupon | 1.00 | 0.63 | +0.38 | $0.52 |

Notes: every criterion passed with the skill. The skill fired on its own.
