# Last results: break-own-work

Run on 2026-11-29 with Claude Code's eval runner (`claude plugin eval plugins/agents --case b-coupon --runs 2 --allow-tools Write,Edit,Bash`), model Claude Opus, two runs per arm, each criterion judged pass or fail by three model votes.

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| b-coupon | 2 | 0.69 | 0.63 | +0.06 |

Notes:

- The skill no longer separates clearly from the baseline on this case. With the skill, the runs wrote and ran a script against a fake database and kept "run" apart from "read"; they failed K4 because minor findings (rounding, end date, code case) had no full steps, expected and actual, and G3 in one run. Without the skill, the answers were good reviews but ran nothing.
- A single run without Bash scored 0.50 against 0.75: the answer read the code and called some attacks "rejected correctly". A writing rule now says a reading finds suspects and a run confirms them.
- The 2026-11-28 run (one per arm): 1.00 against 0.63. A harder case is needed to tell the skill apart again, for example one with a user interface for the cold walk.
- The skill fired on its own in every run.
