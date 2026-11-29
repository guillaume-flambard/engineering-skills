# Last results: map-journeys

Run on 2026-11-29 with Claude Code's eval runner (`claude plugin eval plugins/product --case j-events --runs 1 --allow-tools Write,Edit`), model Claude Opus, one run per arm: the case once with the plugin and once without, each criterion judged pass or fail by three model votes. One run per arm is noisy: treat small gaps as noise.

| Case | With the skill | Without | Difference |
|---|---|---|---|
| j-events | 0.88 | 0.38 | +0.50 |

Notes:

- First run: 0.62 against 0.00. With the skill, G1 failed (the answer made up its own scale of proof, because the skill said "level of proof" without pointing to the decision log's tags), and J3 failed (a screen whose choices had no entry was called "no choice" instead of listing them as missing decisions). The skill now names the tags and asks for every visible choice to be listed; the table shows the run after that change.
- Still failing with the skill: J5 (back-end needs taken from the requests really sent). The answer describes it, but the sandbox has no app, so nothing was sent; the criterion may need a case with a running app to be judged fairly.
- Without the skill, the run proposed a hand-written page with screenshots and failed most criteria. The skill fired on its own.
