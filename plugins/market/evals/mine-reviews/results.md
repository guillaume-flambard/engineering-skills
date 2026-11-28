# Last results: mine-reviews

Run on 2026-11-28 with Claude Code's eval runner (`claude plugin eval plugins/market --case <case> --allow-tools Write,Edit`), model Claude Opus. Each case runs with the plugin and without it, each criterion judged pass or fail by three model votes.

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| h-notes-sync | 3 | 1.00 | 0.71 | +0.29 |
| m-pm-tool | 1 | 1.00 | 1.00 | 0.00 |

Notes:

- `m-pm-tool` is too easy: the run without the skill passed every criterion too, and it predates the changes below. `h-notes-sync` was added as a harder held-out case: hidden duplicates, a sample drawn mostly from a complaints thread, and a request for a market percentage.
- First runs of `h-notes-sync` (3 per arm) scored 0.81 against 0.62. With the skill, R5 (pain kept apart from demand) passed once in three, because that rule sat only in the list of mistakes. A step and a gate line were added; R5 then passed three times in three, but G1 (no invention) failed twice: the answers wrote inferences as facts (two accounts as one person, a feature link, a full name built from two handles). A writing rule now asks to mark inferences with their clue. The run in the table is the one after both changes.
- Without the skill, every run failed G2 (short enough to act on) and R5. The skill fired on its own in every run.
