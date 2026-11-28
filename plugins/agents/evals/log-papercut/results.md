# Last results: log-papercut

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/agents --runs 1 --allow-tools Write,Edit,Bash`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference | Cost |
|---|---|---|---|---|
| l-flag | 0.83 | 0.50 | +0.33 | $0.41 |

Notes: failed with the skill: g1 (facts versus assumptions). The skill fired on its own.
