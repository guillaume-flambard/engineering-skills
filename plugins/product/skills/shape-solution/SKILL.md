---
name: shape-solution
description: "Design a solution before building it: compare three options for one target problem, rough out the chosen one within an appetite (breadboard, flow, screen states, copy, accessibility), list and rank its assumptions, name the rabbit holes and no-gos, and decide whether to test first or ship behind a flag. Use after a problem is framed and ranked, when asked to design a feature or a flow, sketch options, write a pitch or one-pager, or prepare a prototype."
license: MIT
---

# Shape solution: three options, one bounded pitch, the riskiest assumption named

Shaping turns a ranked problem into a solution that is **rough** (room left for the build), **solved** (the main pieces fit) and **bounded** (it stops at the appetite), in Shape Up's words. The product engineer usually designs without a designer, so the pitch also carries the minimum design work: flow, states, copy, accessibility.

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The target problem, its baseline and its test (`frame-problem`).
- The option and its appetite (`rank-options`).
- What exists: the product, its design system or component library, the API and who owns it.

## Steps

1. **Look before you draw.** Note how two or three existing products solve the same job, and which patterns your own product already has for it. Reuse beats invention: copying an existing pattern keeps users' habits (PostHog's handbook).
2. **Three options.** For the target only, three ways that differ in kind, a few lines each (Teresa Torres: compare several, "which looks best?", never "is this one good?"). Give each the same card: its thesis, who it serves best, what it costs in the real product, what it gives up, and its own weaknesses, written by its author. When the choice is visual, show all three on the same screens with the same content, so the person choosing compares instead of imagining. Choose against the problem test and the appetite; one line on why each other option lost.
3. **Elements, not pixels.** Rough out the chosen option as a **breadboard**: places (screens, dialogs), affordances (buttons, fields, key copy), and the lines between them. Use a thick-marker sketch only when the problem is visual. Wireframe detail is too concrete at this stage; prose alone is too vague.
4. **Minimum design artifact.** For each user-facing change:
   - the **flow** of the happy path, screen by screen, with the feedback after each action;
   - a **state table** per screen: empty (first use, no results), loading (feedback within about a second, a spinner for a few seconds, progress beyond ten), partial, overflow (long text, hundreds of items), error (recoverable, total failure), success;
   - the **components** reused from the design system; a new one must be needed in several places and not duplicate an existing one;
   - the **copy**: button labels that say what happens, empty-state text with a next action, error messages near the problem that say how to fix it;
   - **accessibility at design time** (WCAG 2.2 level AA): a keyboard path with visible focus that nothing covers, targets of at least 24 by 24 px, no action that only works by dragging, labels on every field, no meaning carried by colour alone, no re-asking what the user already entered;
   - a five-minute pass on Nielsen's ten heuristics. It is a self-check, not a test with users.
   Done when every screen has all its states and its copy.
5. **Assumptions.** List what must be true for the option to work, across five kinds (Torres, after Marty Cagan's four risks): **value** (people want it), **usability** (they can use it), **feasibility** (it can be built within the appetite with the data and API that exist), **viability** (it works for the business: support, legal, cost, content), **ethics** (could it harm someone). Rank them by importance against existing evidence. The **riskiest assumption** is important and weakly supported.
6. **Rabbit holes and no-gos.** Walk the flow slowly and ask: new technical work never done before? a part whose fit is assumed? a design decision left open? For each, patch it with a simpler decided solution, declare it out of bounds, or cut it. Ask the experts "can this be done in the appetite?", not "can this be done?".
7. **Test first, or ship first.** Pick the cheapest proof for the riskiest assumption (Cagan: the prototype follows the risk):
   - value in doubt: interviews about past behaviour, a fake door, or a live-data prototype for a few users;
   - usability in doubt: a low-fidelity prototype in front of people (`test-with-users`);
   - feasibility in doubt: a short technical spike;
   - viability in doubt: ask support, legal or finance now, not after the build.
   A **throwaway prototype** is the cheapest proof when an agent can build it in hours: write the risk it tests, the fidelity it needs (visual, behaviour, or real data), the success criterion and a deletion date before building it. It lives outside the product code and is never merged into it: building to learn is not building to ship (Marty Cagan, "Prototypes vs Products"; Teresa Torres: throwaway prototypes help only if you throw them away).
   Cheap to verify and easy to undo, behind a flag for a few users: go to `ship-and-learn` and let real use test it. Write the success criterion of the test before running it, and say what a rollout to a few users can prove and what it cannot (with low volume: problems and trends, not causal effects).
8. **Write the pitch.** Problem (one real story and the baseline), appetite, solution (elements and design artifact), riskiest assumption and its test, rabbit holes, no-gos.

If the solution uses a language model, run `eval-ai-feature` before the build.

**Log the decision.** Append one entry to `docs/decision-log.md` (create it if missing): the decision, its evidence tagged [read], [inferred] or [not verified], what would change it, and whether the gate below is met.

Template: [assets/template.md](assets/template.md). Save as `docs/product/pitch-<topic>.md`.

## Writing the document

- Plain words. The reader knows none of the method's terms: say "the details that could eat the time" rather than "rabbit holes", or explain a term once where it first appears. Name no skill or step of this method in the document.
- Short. Leave out empty rows, columns full of "unknown" and sections with nothing in them. Tag facts once, in the evidence list, not on every line.
- Few guesses. Put a number only on thresholds that decide something, mark each "(guess)", and fix it before results come in. Two or three guesses per document is plenty; more means the data step comes first.
- A general claim (a benchmark, a habit of users, a cost) carries its source or "(assumption)". Use only facts from the context, and never invent an example detail.
- Sized for one product engineer unless the context names a team.
- The final message gives the decision, the next action and what is still open, in a few lines. It does not repeat the document or offer to write another one.

## Mistakes, and what to do instead

- A prototype that grows into the product. Delete it on its date; rebuild the slice in `ship-and-learn`.
- One option, presented as the solution. Compare three.
- Polished mocks before the flow and states. Breadboard first; polish comes in the build.
- Only the happy path. Fill the state table; "No results" must not flash while loading.
- A new component because it is quicker. Reuse, or justify it.
- Accessibility left to a later audit. Check it on the flow, at design time.
- Risks listed with no ranking. Name the single riskiest assumption and its test.
- Scope that grows to fill the time. Cut to the appetite; what does not fit is a no-go.

## Ready for the next step when

- [ ] Existing patterns looked at; three options compared on the same card; the choice is explained.
- [ ] Breadboard, flow and a state table for every screen, with copy.
- [ ] Reused components named; any new one justified.
- [ ] WCAG 2.2 AA design-time checks done.
- [ ] Assumptions listed across the five kinds and ranked; the riskiest has a test with a criterion set first.
- [ ] Rabbit holes patched or cut; no-gos written; the pitch fits the appetite.
- [ ] The problem brief's gate is met: a testable problem backed by tagged evidence. Without it, go back to the brief.
- [ ] The decision is logged.

## Worked example (anonymised, November 2026)

Platform for technical challenges. Target: a newcomer cannot tell within 30 seconds what to hand in, how it is scored and whether special hardware is needed. Appetite: one weekend.

- Options: (a) a FAQ block on every challenge; (b) key facts in the header, the take-part steps beside the page, term previews on first use; (c) a guided tour on first visit. Chosen: (b), because it answers the five test questions where the eye lands; (a) repeats text that ages badly; (c) pushes help on people who did not ask.
- Flow: list, challenge, track, take part, send with the command line, follow the status, see the rank. On a phone the action comes first.
- States: the submission panel covers no submission yet, uploading, evaluating, scored, failed with the reason.
- Assumptions: value, one plain sentence explains the scoring [unknown, riskiest]; usability, term previews work by touch [checked in the component library]; feasibility, the API has no field for the explanation, so one is proposed to the server team; viability, every host must write that sentence.
- No-gos: no tour, no modal, no advanced visualisation page.
- Decision: test first, with three to five developers, because value is uncertain and the field depends on another team.

## Next step

Test the riskiest assumption with `test-with-users`, or ship behind a flag with `ship-and-learn`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/shape-solution/](../../evals/shape-solution/).
