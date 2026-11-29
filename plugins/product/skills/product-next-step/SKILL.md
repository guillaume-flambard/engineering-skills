---
name: product-next-step
description: Entry point and router of the product engineer method. Reads the project's decision log, asks a short round of questions with a recommended answer for each, then says which product skill to run next (frame-problem, synthesize-interviews, rank-options, shape-solution, test-with-users, map-journeys, plan-metrics, ship-and-learn, eval-ai-feature), why, and how much process the change deserves. Use at the start of product work, when asked "where do I start", "what is the next product step", "how should I approach this feature", or for the product workflow as a whole.
license: MIT
---

# Product method: ask, then route

One entry point instead of a team of agents. It reads what exists, asks what it cannot find, and names the next skill with its reason. It does not do the work of the other skills.

## The skills

| Skill | Produces | Settles |
|---|---|---|
| `frame-problem` | outcome, evidence, interviews, one target, testable problem | which problem, proved by what |
| `synthesize-interviews` | interview findings tied to participants, with contradictions kept | what people actually do and need |
| `rank-options` | options against the outcome, decisions, appetite | what first, and what would flip the order |
| `shape-solution` | three options, a bounded pitch with flow, states and copy, ranked assumptions | which solution, and what could kill it |
| `test-with-users` | a small moderated round, a decision against a criterion set first | can real people use it |
| `map-journeys` | a journey board generated from the app, each visible choice tied to its decision, each screen's back-end needs | does the product hold together as people go through it |
| `plan-metrics` | value metric, activation, events, guardrails, reading method | how we will know it worked |
| `ship-and-learn` | slices, staged rollout, week-1 and week-4 reviews | did it work, and what next |
| `eval-ai-feature` | success criteria, error analysis, aligned evals | are the model's answers good enough |

Every skill reads and appends to one file per project, the **decision log** (`docs/decision-log.md`, template in [assets/decision-log.md](assets/decision-log.md)). Each skill ends with its gate: "Ready for the next step when".

## Inputs

- The request, as the user wrote it.
- The decision log, `docs/decision-log.md`, and the files in `docs/product/`.

## Steps

1. **Read first.** The decision log, the files in `docs/product/`, and whatever the request points to (the product, analytics, tickets). Facts you can look up are your job, never the user's.
2. **Ask one round of questions**, only about what you could not find, at most five, numbered, each with your recommended answer (the style of Matt Pocock's grill-me):

   ```
   Q1. <question>
   Recommended: <answer, and why in one line>
   ```

   The usual frontier: what outcome this should move; who the users are and whether you can reach some this week; what exists already (a brief, a prototype, a launch); how costly the change is to verify and to undo; whether it uses a language model; any deadline. Ask a question only if its answer changes the route. Wait for the answers; a later round only if an answer opened a new branch.
3. **Find the riskiest unknown** and route to the skill that answers it:
   - the problem is unclear, or the request is a solution ("we need X"): `frame-problem`;
   - interviews were run and nobody has made sense of them: `synthesize-interviews`;
   - several problems or options compete for the same time: `rank-options`;
   - the problem is clear, the solution is not: `shape-solution`;
   - nobody knows whether the solution works, and a throwaway prototype could tell within a day: build one in `shape-solution` (step 7), then `test-with-users`;
   - a prototype exists that nobody has used: `test-with-users`;
   - the product has several screens and nobody can see it whole, or the back-end team asks what each screen needs: `map-journeys`;
   - it is built or about to be, and nobody knows how success will be read: `plan-metrics`;
   - it is ready to release, or released and never reviewed: `ship-and-learn`;
   - the solution uses a language model: add `eval-ai-feature` before the build, whatever the step.
4. **Check the gate behind you.** Before sending the user forward, check the gate of the step before (in the decision log or its file). A missing gate sends them back, with the reason: no shaping without a testable problem and tagged evidence, no release without a metrics plan.
5. **Size the process.**
   - Small and easy to undo (a wording, a known pattern): three lines of brief, a quick shape with its states, release behind a flag, no user test.
   - Uncertain value, or costly to verify or to undo: every step, and test the riskiest assumption before building.
   - In between: every step, each file one screen long.
   With coding agents, building is cheap; checking what was built and reverting it are not. Size by those two.
   A deadline shrinks each step; it does not skip one. Say what it puts at risk.
6. **Answer** in a few lines: the next skill, why (the riskiest unknown), the size of process, and the first thing to do. Append the routing decision to the decision log.

Assume one product engineer unless the context names a team.

## Ready for the next step when

- [ ] The decision log and existing files were read before any question.
- [ ] Every question asked changes the route, and has a recommended answer.
- [ ] The next skill is named with the riskiest unknown it answers.
- [ ] The gate of the previous step was checked, or its absence is the reason for the route.
- [ ] The routing decision is in the decision log.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/product-next-step/](../../evals/product-next-step/).
