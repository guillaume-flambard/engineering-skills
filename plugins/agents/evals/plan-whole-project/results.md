# Last results: plan-whole-project

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/agents --runs 1 --allow-tools Write,Edit,Bash`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference | Cost |
|---|---|---|---|---|
| p-delete-account | 0.89 | 0.56 | +0.33 | $1.08 |

Notes: failed with the skill: g2 (short enough) and w3 (testable criteria), split votes on g1 and g3. The skill fired on its own.
