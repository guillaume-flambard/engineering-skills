# Last results: synthesize-interviews

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/product --case i-invoices --runs 1 --allow-tools Write,Edit`), model Claude Opus, one run per arm: the case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference |
|---|---|---|---|
| i-invoices | 1.00 | 0.71 | +0.29 |

Notes: without the skill, the run failed S2 (findings grouped by situation and goal, with supporting and contradicting ids) and G2 (short enough to act on). With the skill, every criterion passed. The skill fired on its own. The worked example in `SKILL.md` uses a different domain from this case, so a pass is not a copy.

## 2026-11-30, after the research integration

Rerun with Claude Code's eval runner (`--allow-tools Write,Edit,Bash`), model Claude Opus, each criterion judged pass or fail by three votes of the default judge model, after the changes listed in the changelog's Unreleased section (research integration of 2026-11-29).

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| i-invoices | 3 | 0.90 | 0.71 | +0.19 |

Failing with the skill: S2 (grouped by situation and goal with supporting and contradicting ids) in two of three runs, though the syntheses read group by job with ids on both sides; G1 once. Without the skill, S2 and G2 failed in every run. The skill fired on its own.
