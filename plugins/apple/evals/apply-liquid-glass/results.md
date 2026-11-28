# Last results: apply-liquid-glass

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/apple --allow-tools Write,Edit`), model Claude Opus, 1 per arm: each case with the plugin and without, each criterion judged pass or fail by three model votes. Few runs are noisy: treat small gaps as noise.

| Case | Runs | With the skill | Without | Difference |
|---|---|---|---|---|
| a-notes | 1 per arm | 0.86 | 0.57 | +0.29 |

Notes: first run 0.71 against 0.71; a rule was added to all Apple skills (name an API, version or date only if read during the task) and the case was rerun. Still failing with the skill: g1 (facts versus memory). The skill fired on its own.
