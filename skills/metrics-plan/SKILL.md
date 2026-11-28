---
name: metrics-plan
description: Write a measurement plan before instrumenting: one value number, the user path as named events (page and server separated), guardrails with alarms, one falsifiable hypothesis per feature, cohorts instead of A/B when volume is low, and what events must never carry. Use when asked how we will know a feature works, for analytics or tracking events, KPIs, a funnel, an A/B test, or before adding PostHog, Amplitude or similar.
license: MIT
---

# Metrics plan: one value number, one path, a few guardrails

The plan says which number shows value exists, which events lead to it, and what we do when it moves. It is written before the first event is sent.

## Inputs

- The testable problem and the feature table (`problem-brief`).
- The chosen order (`prioritization`) and the test results (`user-test-protocol`).
- The analytics tool **already in place** at the product owner: read it (public bundle, config, docs) before proposing another one.

## Steps

1. **The value number.** One, per period. It counts the moment value exists for both sides (the user has a result, the customer has what they wanted). Three tests: it cannot rise without value rising (a visit, a click, a sign-up can); it is deduplicated (first times only, when a person can repeat the action); it reads without explanation. Done when all three tests pass.
2. **The path as events.** One step, one event, named `object_verb` in the past tense (`track_viewed`, `submission_scored`). For each one:
   - **the source**: page or server. Anything the browser does not see (command line, API, background job, payment, email) comes from the server;
   - **the properties** needed to read it, with no personal data.
   Write the funnel (the event sequence up to the value number) and the segment read, usually newcomers.
3. **Guardrails.** Three or four measures that say a change did harm, each with its reason and alarm threshold. Useful families: quality of the result (error rate), time to value, support or forum signals, page speed.
4. **One hypothesis per feature.** "We expect <effect>, read in <event or guardrail>." It must be able to fail. A feature with no readable hypothesis is flagged.
5. **How to read it.** Write in advance how results are read:
   - unknown or low volume: compare **cohorts before and after** a change, and say how many people each number rests on. Run an A/B test only after a sample-size calculation (Evan Miller's calculator, for instance) shows it can conclude;
   - every number is read next to three test sessions;
   - a number that moves with no change shipped is a question to dig into, not a win.
6. **Privacy.** List what events carry and what they never carry: no name, no email, no typed content, no free text. The tool's own id is the only identifier; collection follows the consent the site already asks for.
7. **Next instrumentation step.** One `track(event, properties)` function, a no-op in development and tests, wired in the components that exist. Server events are a proposal to the team that owns the server.

Template: [assets/template.md](assets/template.md). Save it as `docs/product/metrics-plan.md`.

## Mistakes, and what to do instead

- A board of ten KPIs. One value number, the rest as guardrails.
- Counting visits or sign-ups as success. Count the moment value exists.
- Sending from the page an event only the server sees. Declare it server-side.
- Emails or free text in properties. Content ids, statuses, durations.
- An A/B test on a few dozen people a week. Cohorts, with their size.
- "It will improve engagement". A hypothesis that names the event where it will be read.

## Checklist

- [ ] One value number, which passes the three tests of step 1.
- [ ] Every event has a source (page or server) and properties with no personal data.
- [ ] The funnel and the segment read are written.
- [ ] Every guardrail has its reason and threshold.
- [ ] Every feature has a hypothesis that can fail.
- [ ] The reading method (cohorts, or a justified A/B) is written before collection.
- [ ] The proposed tool is the one already in place, or the gap is justified.

## Worked example (anonymised, November 2026)

A platform for technical challenges; the analytics tool already loaded by the public site was read in its bundle.

- Value number: **first scored solutions per week**, people whose first solution to a challenge received a score.
- Path: `track_viewed` (page), `command_copied` (page), `submission_uploaded` (server, because sending goes through a command line), `submission_scored` with `is_first` (server).
- Guardrails: share of first solutions ending in error (alarm: up two weeks running), time from first view to first score (alarm: the median rises), new forum topics asking how a challenge is scored when it already has an explanation, page speed on a phone.
- Hypothesis: "runs on your laptop" brings more `command_copied` among newcomers, read in the funnel before and after.
- Reading: traffic per challenge unknown, so cohorts before and after, with the size behind each number.

## Next step

Build and roll out in thin slices, with these events inside each slice, using `ship-and-learn`.
