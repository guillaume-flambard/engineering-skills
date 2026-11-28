# Last results: synthesize-interviews

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/product --case i-invoices --runs 1 --allow-tools Write,Edit`), model Claude Opus, one run per arm: the case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference |
|---|---|---|---|
| i-invoices | 1.00 | 0.71 | +0.29 |

Notes: without the skill, the run failed S2 (findings grouped by situation and goal, with supporting and contradicting ids) and G2 (short enough to act on). With the skill, every criterion passed. The skill fired on its own. The worked example in `SKILL.md` uses a different domain from this case, so a pass is not a copy.
