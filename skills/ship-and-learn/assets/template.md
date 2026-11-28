# Release and learning plan: <feature>

Appetite: <time> · Pitch: <link> · Metrics plan: <link>

## Slices

| # | Slice (screen to data) | Scenario | Events | Status |
|---|---|---|---|---|
| 1 | <reaches the moment of value> | <...> | `<...>` | |
| 2 | <...> | | | |
| ~ | <nice-to-have, cut first> | | | |

## Domain risks

| Risk | Test or guard |
|---|---|
| <time zones, duplicates, bounced emails, legal rule, permissions> | <...> |

## Rollout

| Stage | Who sees it | Stop condition |
|---|---|---|
| 1 | me | <...> |
| 2 | team | <...> |
| 3 | 5 to 10% or beta | <guardrail alarm> |
| 4 | everyone | |

"Off" path tested: <yes>. Flag removal date: <YYYY-MM-DD>.

## Review dates, set before widening

- Week 1 (<date>): funnel worst step, 10 to 20 replays, support and feedback.
- Week 4 (<date>): activation against retention, value metric by cohort, guardrails. Thresholds: <numbers, "(guess)" where needed>.

## Decisions

Each review ends with an entry in `docs/product/decision-log.md`: keep, iterate or drop, the evidence (value metric with cohort sizes, guardrails, replays, support), feedback answered, what was cleaned (flag removed, unused parts), and the next loop.
