---
name: plan-metrics
description: "Write a measurement plan before instrumenting a feature: goals, then signals, then one value metric (a per-user rate on the critical event), an activation hypothesis checked against retention, the events with their source (page or server), business and trust guardrails, one falsifiable hypothesis per feature, a reading method fitted to the traffic (cohorts below thousands of users, a sized A/B test above), and what events never carry. Use when asked how we will know a feature works, for analytics or tracking events, KPIs, a funnel, retention, an A/B test, or before adding PostHog, Amplitude or similar."
license: MIT
---

# Metrics plan: one value metric, a checked activation, a few guardrails

The plan says which number shows that value exists, which events lead to it, how it will be read, and what would show harm. It is written before the first event ships, and it ships with the code (`ship-and-learn`).

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The outcome and the problem (`frame-problem`), the pitch (`shape-solution`).
- The traffic: how many users or teams reach the feature per week. If unknown, write "unknown".
- The analytics tool **already in place**. Read its setup before proposing another one.

## Steps

1. **Goals, then signals, then metrics** (Google's HEART paper). Write the goal in plain words first, without worrying about measurement. Then the signals: what users would do if the goal were met, and what they would do if it failed (failure is often easier to see: abandoning, undoing, deleting). Then the metrics. Pick only the HEART categories that apply (happiness, engagement, adoption, retention, task success); not all five.
2. **The value metric.** One number, a **rate per user or per team**, never a raw total (totals grow with the user count). It counts the **critical event**: the action that delivers value (a shared note edited by two people), not a proxy (invites sent, app opened). Three tests: it cannot rise without value rising; it is deduplicated where an action can repeat; it reads without explanation. Set its window to the **usage interval**: the time most users take to repeat the critical event (Amplitude).
3. **Activation hypothesis.** Write a candidate activation: a set of early actions, a count and a window ("two teammates edit the same note within 7 days"). Plan to check it against retention: users who reach it should retain clearly better than the others, around twice as well (Lenny Rachitsky's bar). Try a handful of candidates, keep the one that balances how many reach it and how well it predicts retention (PostHog's method). A plausible step can turn out not to predict retention at all; check before optimising it.
4. **The path as events.** One step, one event, named `object_verb` in the past tense. For each:
   - **source**: page or server. What the browser does not see (emails, background jobs, payments, API calls, command-line tools) comes from the server;
   - **properties** needed to read it, with ids and statuses, no personal data.
   Write the funnel up to the critical event, and the segment read (usually new users or teams).
5. **Guardrails, two kinds** (Ron Kohavi). **Business** guardrails: what must not get worse (retention of existing users, support load, unsubscribes, page speed). **Trust** guardrails: signs the data or the rollout is broken (events missing, an unexpected split between groups), and signs the feature abuses people's trust: when it emails people who did not sign up (invites, shares), watch spam reports, unsubscribes and bounces. Each with its reason and an alarm threshold.
6. **One hypothesis per feature.** "We expect <effect>, read in <metric or event>." It must be able to fail. Expect many to fail: at large companies, about a third of tested ideas improve their metric.
7. **Reading method, fitted to traffic.**
   - Below a few thousand users reaching the feature in the test period: no A/B test. Ship behind a flag, compare cohorts before and after with the guardrails watched, give the size behind every number, and call the result an observation, not a proof. Get the "why" from sessions and interviews.
   - Above that: an A/B test, sized first for the smallest effect worth detecting, run at least one full week, the split checked against the plan (sample ratio mismatch), no stopping at the first good-looking result without a correction for peeking. A surprising win is double-checked before anyone celebrates (Twyman's law).
   - Features where users affect each other (invites, sharing, marketplaces) break the independence an A/B test needs; randomise by team or account, or use cohorts.
   - A number that moves with no change shipped is a question to dig into, not a win.
8. **Privacy.** List what events carry and never carry: no names, no emails (an invitee's email address is personal data too), no typed content, no free text. The tool's own id is the only identifier; collection follows the consent the product already asks for.
9. **Instrumentation step.** One `track(event, properties)` helper, a no-op in development and tests; events ship inside each slice. If another team owns the server, the server events are a proposal to it.

If the feature uses a language model, quality, latency and cost criteria come from `eval-ai-feature`.

**Log the decision.** Append one entry to `docs/decision-log.md` (create it if missing): the decision, its evidence tagged [read], [inferred] or [not verified], what would change it, and whether the gate below is met.

Template: [assets/template.md](assets/template.md). Save as `docs/product/metrics-plan.md`.

## Writing the document

- Plain words. The reader knows none of the method's terms: say "the details that could eat the time" rather than "rabbit holes", or explain a term once where it first appears. Name no skill or step of this method in the document.
- Short. Leave out empty rows, columns full of "unknown" and sections with nothing in them. Tag facts once, in the evidence list, not on every line.
- Few guesses. Put a number only on thresholds that decide something, mark each "(guess)", and fix it before results come in. Two or three guesses per document is plenty; more means the data step comes first.
- A general claim (a benchmark, a habit of users, a cost) carries its source or "(assumption)". Use only facts from the context, and never invent an example detail.
- Sized for one product engineer unless the context names a team.
- The final message gives the decision, the next action and what is still open, in a few lines. It does not repeat the document or offer to write another one.

## Mistakes, and what to do instead

- A dashboard of ten KPIs. One value metric; the rest are guardrails.
- Counting invites sent, sign-ups or visits as success. Count the critical event, per user.
- Retention measured on "opened the app". Measure the return on the critical event, over the usage interval.
- An activation event chosen by intuition and never checked. Compare its retention with the average.
- Emails or free text in event properties. Ids, statuses, durations.
- An A/B test on a few hundred users. Cohorts with their size, labelled as observations.
- Peeking at an A/B test daily and stopping when it looks good. Size it, run full weeks, correct for peeking.

## Ready for the next step when

- [ ] Goals, signals and metrics are written in that order; only relevant HEART categories kept.
- [ ] One value metric, a per-user or per-team rate on the critical event, with its window.
- [ ] An activation hypothesis with a plan to check it against retention.
- [ ] Every event has a source and properties without personal data.
- [ ] Business and trust guardrails, each with a threshold.
- [ ] Every feature has a hypothesis that can fail.
- [ ] The reading method matches the traffic; an A/B test, if any, is sized and has its hygiene rules.
- [ ] The decision is logged. Nothing is released before this plan exists.

## Worked example (anonymised, November 2026)

A platform for technical challenges; the analytics tool the public site already loads was read in its bundle.

- Goal: newcomers get a first result. Signal of failure: a first solution that ends in error, or a forum question about scoring.
- Value metric: share of newcomers whose first solution is scored within 7 days of their first visit (critical event: `submission_scored` with `is_first`, server side).
- Activation hypothesis: copied the command and uploaded within the first session; to check against 30-day return.
- Events: `track_viewed` and `command_copied` (page); `submission_uploaded` and `submission_scored` (server, because sending goes through a command-line tool).
- Guardrails: business, share of first solutions in error (alarm: up two weeks running), page speed on a phone; trust, page and server event counts drifting apart.
- Reading: traffic per challenge unknown, so cohorts before and after, with the size behind each number.

## Next step

Ship the events inside each slice with `ship-and-learn`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/plan-metrics/](../../evals/plan-metrics/).
