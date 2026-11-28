# Metrics plan: <feature>

Date: <YYYY-MM-DD> · Tool: <already in place, where it was read> · Traffic reaching the feature: <n per week, or unknown>

## Goals, signals, metrics

| Goal (plain words) | Signal of success | Signal of failure | Metric |
|---|---|---|---|
| <...> | <...> | <abandon, undo, error> | <per-user rate> |

HEART categories kept: <...>, and why the others are left out.

## Value metric

**<rate> per <user or team> within <usage interval>**. Critical event: `<event>`. Deduplication: <...>.

## Activation hypothesis

<actions, count, window>. Checked by: retention of those who reach it vs the average, at <30 days, 3 months>. Other candidates: <...>.

## Events

| Step | Event | Source | Properties (no personal data) |
|---|---|---|---|
| <step> | `<object_verb>` | page | `<...>` |
| <step> | `<object_verb>` | server | `<...>` |

Funnel: `<a>` then `<b>` then `<critical event>`, for <segment>.

## Guardrails

| Kind | Guardrail | Why | Alarm |
|---|---|---|---|
| Business | <...> | <...> | <threshold> |
| Trust | <...> | <...> | <threshold> |

## Hypotheses

| Feature | We expect | Read in |
|---|---|---|
| <...> | <effect that can fail> | <metric, event> |

## Reading method

<Cohorts before and after, with sizes, labelled as observations / A/B test: smallest effect worth detecting <...>, sample per group <...>, duration <full weeks>, randomised by <user, team>, split check, peeking rule>.

## Privacy

Events carry: <ids, statuses, durations>. Never: names, emails (including invitees'), typed content, free text. Consent: <existing>.
