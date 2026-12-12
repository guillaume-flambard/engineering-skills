---
name: ship-and-learn
description: "Build and release a shaped solution and learn from it: vertical slices that deliver end-to-end value early, scope cut to the appetite, a staged rollout behind a flag with stop conditions, events shipped inside each slice, a week-1 and week-4 review (funnel, session replays, support, activation against retention), every piece of feedback answered, the flag removed, and a logged decision. Use when a pitch is ready to build, when planning a release, rollout or feature flag, after a launch, or when asked \"did it work?\"."
license: MIT
---

# Ship and learn: thin slices, a small group first, a review on set dates

Shipping is the last step of the method and the first of the next loop. PostHog's handbook sums up the habit: descope, ship to a few people first, check that what you built is used, watch sessions, answer feedback. This skill makes it a routine for one engineer.

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The pitch with its appetite, rabbit holes and no-gos (`shape-solution`).
- The metrics plan (`plan-metrics`): value metric, activation hypothesis, events, guardrails, reading method.
- The test result, if a test was run.

## Steps

1. **Vertical slices.** Cut the pitch into slices that each go from the screen to the data and give a user something whole, however small. Layers (all the model, then all the logic, then the UI) are not slices. The first slice reaches the moment of value within the first third of the appetite. Each slice has its checkable scenario and its events. Build each slice with `plan-whole-project`; a cross-module or high-risk slice goes through `break-own-work` before its first rollout stage.
2. **Scope against the appetite.** Fixed time, variable scope (Shape Up). Mark nice-to-haves with "~" and cut them first. For each piece ask: is it a must-have for this release, or new to this release, or an edge case? Compare the result with today's baseline, not with an ideal. At the end of the appetite, do not extend by default: ship what is done, or go back to shaping.
3. **Domain risks.** List what can go wrong in production for this feature (time zones and dates, retries and duplicates, emails that bounce, money, legal rules, permissions) and give each a test or a guard before release.
4. **Staged rollout.** Release behind a flag: yourself, then the team, then 5 to 10% or a beta group, then everyone (PostHog's practice). For each stage write who sees it and the **stop condition** (a guardrail alarm, an error rate). Test the "flag off" path too. Write the flag's removal date when you create it.
   Before opening a stage, pass its gate. **Private beta**: the first-value journey works end to end, serious blockers are assessed, permissions and security basics are checked, feedback has a path, rollback is tested. **Everyone**: all of that, plus activation seen in representative users of the beta, an owner for support and incidents, and a plan to reach users. In a regulated domain, add its legal and safety gates. Deploying, emailing users and announcing stay a person's decision.
5. **Events ship with the slice.** Before widening, check that one real event of each kind arrived, from the right source.
6. **Fix the review dates first.** Before widening, write when you will read the results and against what: the value metric, the guardrails, this feature's hypothesis, with starting thresholds.
7. **Week 1 review.** Open the funnel up to the critical event, find the worst step, and watch 10 to 20 session replays of people who dropped there. Read support tickets and feedback about the feature. Fix the obvious blockers.
8. **Week 4 review (or the usage interval).** Check the activation hypothesis against retention, read the value metric by cohort, check the guardrails. Use the reading method of the metrics plan: below thousands of users, before-and-after cohorts with their size, called observations. A surprising win is double-checked before it is announced.
9. **Close the loop.** Answer every person who gave feedback: with the change shipped, an issue they can follow, or the reason it will not happen. Fast answers get more answers.
10. **Decide, clean, log.** Keep, iterate or drop, with the evidence (several signals, never one). Remove the flag once it is at 100%, and features nobody uses. One log entry per decision, then back to `frame-problem` with what you learned.

**Log the decision.** Append one entry to `docs/decision-log.md` (create it if missing): the decision, its evidence tagged [read], [inferred] or [not verified], what would change it, and whether the gate below is met.

Template: [assets/template.md](assets/template.md). Decisions go to the shared decision log.

## Writing the document

- Plain words. The reader knows none of the method's terms: say "the details that could eat the time" rather than "rabbit holes", or explain a term once where it first appears. Name no skill or step of this method in the document.
- Short. Leave out empty rows, columns full of "unknown" and sections with nothing in them. Tag facts once, in the evidence list, not on every line.
- Few guesses. Put a number only on thresholds that decide something, mark each "(guess)", and fix it before results come in. Two or three guesses per document is plenty; more means the data step comes first.
- A general claim (a benchmark, a habit of users, a cost) carries its source or "(assumption)". Use only facts from the context, and never invent an example detail.
- Sized for one product engineer unless the context names a team.
- The final message gives the decision, the next action and what is still open, in a few lines. It does not repeat the document or offer to write another one.

## Mistakes, and what to do instead

- Layers presented as slices. Each slice works end to end.
- Extending the deadline by default. Cut scope, or reshape.
- Everyone gets it on day one. Stages behind a flag, each with a stop condition.
- Events added weeks later. Ship them with the slice.
- Reading results whenever someone remembers. Fix the dates before widening.
- Feedback left unanswered. Answer each person, even with a no.
- Flags that live forever. Write the removal date at creation.

## Ready for the next step when

- [ ] Slices are vertical; the first reaches value within a third of the appetite.
- [ ] Nice-to-haves marked and cut first; no default extension.
- [ ] Domain risks listed, each with a test or a guard.
- [ ] Each rollout stage has who, a stop condition and a passed gate (private beta, then everyone); the "off" path is tested; the flag has a removal date.
- [ ] Events seen arriving before widening; review dates and thresholds written first.
- [ ] Week-1 and week-4 reviews done; feedback answered; decision logged.
- [ ] A metrics plan exists; without it, the release waits.
- [ ] Decisions are logged. The feature is not "done" before the week-4 review is logged.

## Worked example

Not yet run on a real launch; this is the plan for the challenge platform of the other skills, labelled as a plan. Slice 1, the header facts and the "runs on your laptop" line; slice 2, the scoring explanation; slice 3, the term previews. Each behind a flag for newcomers, with its events. Stop condition: first-solution errors up by more than 5 points (guess). Week 1: replays of newcomers who left the track page without copying a command. Week 4: newcomers' first-scored rate, before and after, with the size of each cohort.

## Next step

Start the next loop with `frame-problem`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/ship-and-learn/](../../evals/ship-and-learn/).
