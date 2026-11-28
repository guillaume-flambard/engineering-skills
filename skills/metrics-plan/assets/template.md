# Metrics plan: <project>

Date: <YYYY-MM-DD> · Analytics tool: <tool already in place, and where it was read> · Collecting now: <yes, no>

## The value number

**<number> per <period>**: <exact definition, with the deduplication>.

- It counts the moment <value for the user> and <value for the customer>.
- It cannot rise without value, unlike <visits, clicks, sign-ups>.

## The path

| Step | Event | Source | Properties |
|---|---|---|---|
| <step> | `<object_verb>` | page | `<...>` |
| <step> | `<object_verb>` | server | `<...>` |

Funnel: `<a>` then `<b>` then `<c>`, by <dimension>, for <segment>.

## Guardrails

| Guardrail | Why | Alarm |
|---|---|---|
| <measure> | <what a rise or a drop would mean> | <threshold> |

## One hypothesis per feature

| Feature | We expect | Read in |
|---|---|---|
| <...> | <effect that can fail> | <event, guardrail> |

## How we read it

- Volume: <read: source, or unknown>. So: <cohorts before and after, with size / A/B, sample size computed: n>.
- Every number is read next to three test sessions.
- A number that moves with no change shipped is a question.

## Privacy

Events carry: <content ids, statuses, durations>. Never: name, email, typed content, free text. Identifier: the tool's own. Consent: <the one the site already asks for>.

## Next instrumentation step

<single `track()` function, no-op in dev and tests, where it is wired; server events proposed to <team>>.
