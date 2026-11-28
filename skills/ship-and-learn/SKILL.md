---
name: ship-and-learn
description: Ship a shaped solution in thin vertical slices, roll it out to a small group first, read the result against the value number on a date fixed in advance, close the loop with every user who gave feedback, and log the decision (keep, iterate, drop). Use when a pitch is ready to build, when planning a rollout or feature flag, after a launch to review results, or when asked "did it work?".
license: MIT
---

# Ship and learn: thin slices, a small group first, a readout on a set date

Shipping is the last step of the method and the first of the next loop. PostHog's handbook puts it bluntly: descope as much as possible, ship to a few people first, then check usage, watch sessions and answer feedback. This skill makes that a routine.

## Inputs

- The pitch (`shape-solution`), with its appetite and no-gos.
- The test result if one was run (`user-test-protocol`).
- The metrics plan (`metrics-plan`): value number, events, guardrails.

## Steps

1. **Slice.** Cut the pitch into vertical slices: each one goes from the screen to the data and gives the user something whole, however small. Order them so the first slice reaches the moment of value. Each slice points to its checkable scenario. Done when the first slice fits in a fraction of the appetite.
2. **Roll out to a small group.** First slice behind a feature flag, for the team or a few users, then wider. Write who sees it at each stage and what would make you stop (a guardrail alarm).
3. **Wire the measure with the slice.** The events of the metrics plan ship with the code they describe, not after. Check one real event arrives before widening the rollout.
4. **Fix the readout date.** Before widening, write when you will read the result (a date, or a number of people reached) and against what: the value number, the guardrails, the hypothesis of this feature.
5. **Read.** On that date, put side by side: the numbers (with how many people they rest on), three session recordings or observed sessions, and what support or the forum says. A number that moved with no change shipped is a question, not a result.
6. **Close the loop.** Answer every person who gave feedback: with the change shipped, an item added to the plan, or the reason it will not happen.
7. **Decide and log.** One entry per readout: keep, iterate, or drop, with the evidence. Then go back to `problem-brief` with what you learned: a new target, or the same one, sharper.

Template: [assets/template.md](assets/template.md). Keep the log as `docs/product/decision-log.md`, newest entry first.

## Mistakes, and what to do instead

- A horizontal slice (all the database, then all the UI). Cut so each slice works end to end.
- Releasing to everyone at once. Start with a small group behind a flag.
- Adding events weeks after launch. Ship them with the slice.
- Reading results whenever someone remembers. Fix the date before widening.
- Feedback left unanswered. Reply to each person, even with a no.
- A launch with no decision. Log keep, iterate or drop, with the evidence.

## Checklist

- [ ] Slices are vertical; the first reaches the moment of value within a fraction of the appetite.
- [ ] Each rollout stage says who sees it and what stops it.
- [ ] Events ship with the slice, and one real event was seen.
- [ ] The readout date and criterion were written before widening.
- [ ] The readout puts numbers, sessions and support side by side.
- [ ] Every piece of feedback has an answer.
- [ ] The decision is logged and the next loop is named.

## Worked example

This skill has not yet been run on a real launch. Planned use on the platform above, labelled as a plan, not a result: slice 1, the header facts and the "runs on your laptop" line; slice 2, the scoring explanation; slice 3, the term previews. Each slice behind a flag for newcomers, with its events from the metrics plan, and a readout after the first hundred newcomers or four weeks, whichever comes first.

## Next step

Start the next loop with `problem-brief`.
