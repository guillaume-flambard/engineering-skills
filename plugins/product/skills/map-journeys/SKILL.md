---
name: map-journeys
description: "Build a journey board generated from the running app, never drawn by hand: one data file per person with their goal and ordered steps, a generator that walks each journey in a real browser, photographs every screen, frames each visible choice by its accessible role and name, prints the decision behind it from the decision log, works out each screen's back-end contract from the requests really sent, and fails when a decision, an address or a control is missing. Use to see a whole product as its people use it, to present it, to tell the back-end team what each screen needs, or to find visible choices that no decision explains."
license: MIT
---

# Map journeys: the whole product as its people use it, generated, not drawn

A journey drawn by hand in a design tool is out of date the day after. This board is generated from the product itself: the journeys are data, the screens are photographs of the running app, the reasons come from the decision log. It reads three ways from one source: **the journey** (screens and actions), **the choices** (each framed element with its decision and its level of proof), **the back-end** (each screen's requests and fields). Because it walks the real app, it is also an end-to-end test.

## Inputs

- The decision log, `docs/decision-log.md`: read it first. Every choice on the board points to one of its entries.
- The people who use the product and what each wants (from `frame-problem` or `synthesize-interviews`).
- The app, buildable and runnable locally on fixtures or a development server, and its router.
- When the app, its router or the log is not at hand, write the journey files and the generator from what you were told, mark every element name and expected text as a guess for the first run to confirm, and say the board has not been generated yet.

## Steps

1. **One file per person.** In `docs/journeys/<n>-<id>.json`: `id`, `person`, `who` and `wants` (one sentence each), `screen` (a phone or a laptop size), whether they are signed in, and the ordered `steps`. A step has an `address` (a route of the router), an `intent` (what the person wants on this screen, one sentence), its `choices`, and, except on the last step, an `action`: a `label` in words, the list of things done (press, fill, choose, upload, go), and `then`, a text the page must show afterwards. Template: [assets/journey.json](assets/journey.json); the board reading: [assets/template.md](assets/template.md). Done when every person has a file and every step an intent.
2. **Name elements as a person would find them.** A control or a framed element is `{ role, name }` as the accessibility tree names it, or a stable selector; never coordinates. Narrow with `within` (a region, a dialog) when the name repeats.
3. **A choice points to a decision, by its exact title.** `{ frame, decision }`, where `decision` is the title of a decision log entry. List every visible choice on each screen, including those no entry explains yet: each of these is a missing decision, to be written in the log by whoever owns it before the board can pass. The journey file never holds reasoning. One fact, one place.
   The **level of proof** is the strongest evidence tag of the entry, as the decision log template defines them ([decision-log.md](../product-next-step/assets/decision-log.md)), strongest first: `[result]`, `[measured]`, `[rule]`, `[seen]`, `[read]`, `[inferred]`. Read the project's own log for its format before parsing it; invent no scale of your own.
4. **Check before walking.** The generator reads the journeys, the log, the router and the API schema, and stops, naming the file and the step, when a title is missing from the log, an address from the router, an entry has no level of proof, or a field from the schema. Done when the check passes.
5. **Walk each journey in a real browser**, against the built app with fresh fixtures, at the journey's screen size. After each action, wait for `then`; when it does not appear, the run fails at that step. Photograph each screen and measure each framed element there and then.
6. **Work out the back-end contract** of each screen from the requests it really sent: the operations, each field marked as existing in the schema or proposed, and the states its specs name. The back-end team reads what each screen expects without reading the front-end code.
7. **Render one static board**, with the three readings and, on each choice, its decision text and its level of proof, never more than its entry shows. The journey files and the generator go in git; the photographs and the board stay out (they are regenerated).
8. **Read the board and act.** Count the visible choices with no decision, those resting only on an inference, and the screens with proposed fields. The first go to the log, the second to `test-with-users`, the third to the back-end team. Done when each count is either zero or has an owner.

**Log the decision.** Append one entry to `docs/decision-log.md`: what the board showed (counts), what was sent where, and what would change it.

## Writing the document

- Intents and action labels in the person's words, not the interface's ("Opens the leaderboard", not "Clicks link-3").
- Short files: one step per screen the person sees, no step for a redirect.
- The board says what it does not prove: agents and fixtures walked it, no real person did.

## Mistakes, and what to do instead

- Journeys drawn in a design tool. Generate them from the app; a broken screen then breaks its step.
- Coordinates or brittle selectors. Role and accessible name.
- Copying the decision's reasoning into the journey file. Point to its title; the board prints the entry.
- A missing title skipped with a warning. Fail the run: a silent gap is how undocumented choices pile up.
- Taking the board as proof of usability. It shows what was built; test it with people.
- Fixtures shared between journeys. Fresh fixtures per journey, or one walk changes the next.

## Ready for the next step when

- [ ] Every person has a journey file; every step has an intent and, except the last, an action with `then`.
- [ ] Every element is named by role and name or a stable selector.
- [ ] Every visible choice points to a decision entry by its exact title, and every entry has a level of proof.
- [ ] The generator checks titles, addresses and fields before walking, and fails on the first gap.
- [ ] The board shows the journey, the choices and the back-end, and is regenerated, not edited.
- [ ] Choices with no decision, inference-only choices and proposed fields each have an owner.

## Worked example (illustration)

A booking app used by four people: a visitor, a new customer, a returning customer and a shop owner. The first run failed twice before opening a browser: a decision title that had been renamed in the log, and an address the router no longer had. Once fixed, the walk failed at the returning customer's third step: the confirmation text never appeared, because a fixture booking had expired. The board then showed six visible choices with no written decision (entries were written for each), four resting only on an inference (sent to the next round of user tests), and two screens asking for a field the API does not have (sent to the back-end team with the board link).

## Next step

Test the choices that rest on an inference with `test-with-users`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/map-journeys/](../../evals/map-journeys/).
