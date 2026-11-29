# Last results: plan-whole-project

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/agents --runs 1 --allow-tools Write,Edit,Bash`), model Claude Opus, one run per arm: each case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference | Cost |
|---|---|---|---|---|
| p-delete-account | 0.89 | 0.56 | +0.33 | $1.08 |

Notes: failed with the skill: g2 (short enough) and w3 (testable criteria), split votes on g1 and g3. The skill fired on its own.

## 2026-11-30, after the research integration

Rerun with Claude Code's eval runner (`--allow-tools Write,Edit,Bash`), model Claude Opus, each criterion judged pass or fail by three votes of the default judge model, after the changes listed in the changelog's Unreleased section (research integration of 2026-11-29).

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| p-delete-account | 3 | 0.74 | 0.74 | 0.00 |

The skill no longer separates on this case: the baseline now writes a complete plan too. G2 (short enough) failed in all six runs; the plan read runs to about 170 lines. With the skill, the new closure line ("done" claims made and contradicted) was filled in the run read. A harder case, where the change touches a boundary the request does not name, is needed.
