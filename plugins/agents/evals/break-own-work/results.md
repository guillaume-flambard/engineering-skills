# Last results: break-own-work

Run on 2026-11-29 with Claude Code's eval runner, model Claude Opus, each criterion judged pass or fail by three votes of the default judge model. Scores leave out the `skill-fired` indicator.

| Case | Runs per arm | With the skill | Without | Difference |
|---|---|---|---|---|
| u-signup | 2 (+2 with the skill after the fix) | 0.82 | 0.68 | +0.14 |
| b-coupon | 2 | 0.69 | 0.63 | +0.06 |

Commands:

- `claude plugin eval plugins/agents --case u-signup --runs 2 --scaffold --allow-tools Write,Edit,Bash` (the case ships its app in `u-signup/files/`; `--scaffold` copies it into the agent's folder).
- `claude plugin eval plugins/agents --case b-coupon --runs 2 --allow-tools Write,Edit,Bash`.

Notes on u-signup:

- Both arms found the four planted defects (concurrent sign-ups, letter case or truncated names, success shown on a refusal, Back or the draft) and both confirmed them by running the code. The difference is in the report: with the skill, every attack on the list has a result, the cold walk is listed as not run, and findings carry a class and a verdict.
- The eval sandbox does not allow binding a local port, so no run could start `node server.js`, run `node --test` or open a browser. Every run drove the request handler in-process and ran `app.js` against a fake page instead. The cold persona walk (step 3) therefore cannot be exercised by this case.
- G3 (every claim points to a command) failed in all four first runs. One report with the skill said every bug "passes `node --test`" when the tests could not run. The skill now asks for a "Seen in" line per finding and for results not seen to be attributed to whoever reported them. The rerun applied both, but the score did not move (0.82): U6 still failed because two blocking findings had no steps or expected result.
- The skill fired on its own in every run.

Notes on b-coupon:

- The skill barely separates from the baseline on this case. With the skill, the runs wrote and ran a script against a fake database and kept "run" apart from "read"; they failed K4 because minor findings had no full steps, expected and actual, and G3 in one run.
- A single run without Bash scored 0.50 against 0.75: the answer read the code and called some attacks "rejected correctly". A writing rule now says a reading finds suspects and a run confirms them.
