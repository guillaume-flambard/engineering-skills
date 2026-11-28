# Evals: how each skill is tested, and how to rerun

Every skill ships an `evals/` folder:

| File | What it holds |
|---|---|
| `triggers.md` | prompts that should load the skill on its own, and plain engineering prompts that should load no product skill |
| `cases/<case>/` | a realistic request (`prompt.txt`) and the material the agent gets (`context.md`, when there is one) |
| `rubric.md` | the scoring criteria, taken from the published methods in `docs/research/`, not from the skill's own text |
| `results.md` | the last scores, with the date, the model and what was run |

Two questions are tested: **does the agent pick the skill** (triggers), and **is the output better with it** (quality, scored blind against a run without the skills).

## Rerun a quality case in Claude Code

From the repository root, for one case of one skill (here `metrics-plan`, case `h-metrics`):

```bash
SKILL=metrics-plan CASE=h-metrics
```

```bash
mkdir -p /tmp/pe-evals/with /tmp/pe-evals/without
```

```bash
cp -R skills/$SKILL/evals/cases/$CASE/. /tmp/pe-evals/with/ && cp -R skills/$SKILL/evals/cases/$CASE/. /tmp/pe-evals/without/
```

```bash
mkdir -p /tmp/pe-evals/with/.claude/skills && for s in skills/*/; do ln -s "$PWD/${s%/}" /tmp/pe-evals/with/.claude/skills/; done
```

Then, in each of the two folders, run the same prompt. `--setting-sources project,local` keeps your personal settings and hooks out of the comparison:

```bash
cd /tmp/pe-evals/with && claude -p "$(cat prompt.txt)" --model sonnet --setting-sources project,local --permission-mode acceptEdits --allowedTools "Read Write Edit Glob Grep Skill" --max-turns 15
```

```bash
cd /tmp/pe-evals/without && claude -p "$(cat prompt.txt)" --model sonnet --setting-sources project,local --permission-mode acceptEdits --allowedTools "Read Write Edit Glob Grep Skill" --max-turns 15
```

Keep each run's written files and final message. Rename the two answers X and Y in a random order, and note privately which is which.

## Score blind

Give a separate agent (a fresh session or a subagent) this prompt, with the case folder, the rubric and the two answers:

> You are a strict, independent judge of product-work documents. Read the rubric, the case's prompt and context, then answers X and Y. Score each independently on the general criteria and the case's criteria, 0, 1 or 2 each, plus usefulness 0 to 4 and the number of facts or figures presented as known that are not in the prompt or context and not flagged as a guess. Do not reward length or formatting; reward correct method and usefulness to a solo product engineer. You do not know how X and Y were produced. Give the totals, which is better and why in one sentence, and the two or three main weaknesses of each.

Then reveal which answer used the skill, and update `results.md`.

## Rerun the trigger cases

Run each prompt of `triggers.md` in a folder where the skills are installed, without naming the skill, and look at whether the agent loaded it. In Claude Code the stream shows it:

```bash
claude -p "<prompt>" --model sonnet --setting-sources project,local --max-turns 4 --output-format stream-json --verbose | grep -o '"name":"Skill","input":{"skill":"[a-z-]*"'
```

In Codex, `codex debug prompt-input` lists the skills it can see, without calling a model.

## Read the results honestly

- One run per case is noisy: a one or two point gap means little. Rerun a case three times before trusting a small difference.
- The judge is a model too. Read its notes, not just the totals.
- A case the skill was revised against is not a test of that skill; add held-out cases (round r1 in `results.md`) before claiming a gain.
- When you change a skill, rerun its cases and replace `results.md`. A result older than the skill's last change says so.
