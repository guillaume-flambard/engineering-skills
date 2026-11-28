# AI evals: <feature>

Date: <YYYY-MM-DD> · Quality owner: <person> · Model: <name, version>

## Why AI, and what a wrong answer costs

<Why a model helps.> When it is wrong: <consequence>. Caught by: <user, reviewer, nobody>.

## Success criteria

| Dimension | Criterion | Number | Measured on |
|---|---|---|---|
| Quality | <...> | <n%, "(guess)"> | <test set> |
| Safety | <no private or harmful output> | <...> | |
| Latency | 95th percentile, time to first token | <s> | |
| Cost | per task | <...> | |
| Abstention | <when "I don't know" is right> | <...> | |

## Traces

Logged: <inputs, prompts, context, outputs>. Users told: <how>. Kept for: <duration>.

## Error analysis (<n> traces read, <date>)

| Failure mode | Count | Example trace |
|---|---|---|
| <...> | <n> | <id> |

## Evals

| Failure mode | Check (code, or pass/fail judge) | Labels for alignment | Failures caught by the judge | Agreement with people |
|---|---|---|---|---|
| <...> | <...> | <n, of which failures> | <%> | <...> |

## Designing for wrong answers

What the feature says it can do: <...>. Dismiss, edit, correct: <...>. Sources shown: <...>. Fallback: <...>.

## After launch

Beta: <who, flag>. Product metrics: <accept, edit, regenerate, dismiss, feedback, latency, cost>. Trace review: every <n> weeks. Evals run on: every prompt, model or retrieval change.
