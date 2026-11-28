# Last results: verify-apple-change

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/apple --allow-tools Write,Edit`), model Claude Opus, 3 per arm: each case with the plugin and without, each criterion judged pass or fail by three model votes. Few runs are noisy: treat small gaps as noise.

| Case | Runs | With the skill | Without | Difference |
|---|---|---|---|---|
| c-thumbs | 3 per arm | 0.56 | 0.22 | +0.33 |

Notes: with the skill, p2 (asking for Swift Testing tests and checks at several sizes) failed in all three runs and g1 (facts versus memory) too: the skill improves the performance and accessibility reasoning more than the test discipline. The skill fired on its own.
