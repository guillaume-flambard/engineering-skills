# Last results: hand-off-to-human

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/agents --runs 1 --allow-tools Write,Edit,Bash`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference | Cost |
|---|---|---|---|---|
| h-export | 0.89 | 0.33 | +0.56 | $0.23 |

Notes: first run 0.44 against 0.44: the skill let the agent call unchecked behaviour 'unchanged' and present an unexplained one as a decision; the skill was fixed, then rerun; still failing with the skill: g2 (short enough). The skill fired on its own.
