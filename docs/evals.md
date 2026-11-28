# Evals: how each skill is tested, and how to rerun

Every skill has an eval folder, `plugins/<family>/evals/<skill>/` (Claude Code refuses eval cases inside `skills/`):

| File | What it holds |
|---|---|
| `<case>/prompt.md` | a realistic request, with the material the agent gets, and the run settings in its frontmatter |
| `<case>/graders/skill-fired.md` | checks that the agent loaded the skill on its own |
| `<case>/graders/<criterion>.md` | one pass/fail criterion each, judged by a model, taken from the published methods in `docs/research/` |
| `rubric.md` | the same criteria, readable in one place |
| `triggers.md` | prompts that should load the skill, and plain engineering prompts that should load no product skill |
| `results.md` | the last scores, with the date, the model and what was run |

Two questions are tested: **does the agent pick the skill**, and **is the output better with it than without**.

## Rerun with Claude Code's eval runner

`claude plugin eval` (Claude Code 2.1.269 or later, [docs](https://code.claude.com/docs/en/plugin-evals)) runs each case with the plugin and again without it, scores both with the graders, and prints the difference. From the repository root:

```bash
claude plugin eval plugins/product --tag metrics-plan --allow-tools Write,Edit
```

One case only, one run, nothing published:

```bash
claude plugin eval plugins/product --case h-metrics --runs 1 --no-publish --allow-tools Write,Edit
```

`--allow-tools Write,Edit` lets the agent write its document, as the cases ask; without it the runner withholds those tools. The first run asks you to trust the plugin folder. Results land in `plugins/product/evals/results/<timestamp>/` (an `aggregate-result.json` and a `report.html`); copy the summary into the skill's `results.md`. The cases run three times by default (`runs: 3` in `prompt.md`): each run costs model calls, so start with one case. `--max-cost-usd` sets a ceiling.

## How the published scores were made

The scores in `results.md` (rounds r0 and r1, 2026-11-28) were made before the switch to the eval runner: each case ran once with the skills and once without, with personal settings off (`claude -p ... --setting-sources project,local`), and one separate judge scored both answers blind against `rubric.md`. The criteria are the same; the runner adds three runs per case and a model vote per criterion.

## Rerun the trigger cases

Run each prompt of `triggers.md` where the plugin is installed, without naming the skill, and look at whether the agent loaded it. In Claude Code the stream shows it:

```bash
claude -p "<prompt>" --model sonnet --setting-sources project,local --max-turns 4 --output-format stream-json --verbose | grep -o '"skill":"[a-z:-]*"'
```

In Codex, `codex debug prompt-input` lists the skills it can see, without calling a model.

## Read the results honestly

- One run per case is noisy: a one or two point gap means little. Use three runs before trusting a small difference.
- The judge is a model too. Read its notes, not just the totals.
- A case the skill was revised against is not a test of that skill; keep held-out cases (the `h-` cases) for claims of a gain.
- When you change a skill, rerun its cases and replace `results.md`. A result older than the skill's last change says so.
