---
name: shape-solution
description: Design a solution before building it: three options for one target problem, one chosen and bounded by an appetite, the user journey, the four risks (value, usability, feasibility, viability) with the riskiest assumption named, and the no-gos. Use after a problem is framed and ranked, when asked to design a feature, sketch options, write a pitch or one-pager, or decide whether to test first or ship behind a flag.
license: MIT
---

# Shape solution: three options, one bounded pitch, the riskiest assumption named

Shaping turns a ranked problem into a solution that is **rough** (room left for the build), **solved** (the main pieces fit) and **bounded** (it stops at the appetite). These three words come from Shape Up (Basecamp). The pitch also says what could kill the idea, so the next step tests the right thing.

## Inputs

- The target problem, its test and its blocker table (`problem-brief`).
- The chosen option and its appetite (`prioritization`).
- What exists: the current product, the design system, the API and who owns it.

## Steps

1. **Three options.** For the target only, sketch three different ways to solve it, in a few lines each (Teresa Torres: compare several, never fall for the first). One of them may be the boring one. Done when the three differ in kind, not in detail.
2. **Pick one and say why.** Choose against the problem test and the appetite. Write one line on why each other option lost.
3. **The journey.** Write the user's path through the chosen option, step by step, from arrival to the moment value exists, before any screen. Note what comes first on a phone. A rough sketch or a list beats a polished mock at this stage.
4. **The four risks** (Marty Cagan, SVPG). For each, one line of evidence or "unknown":
   - **value**: will people want it, or does it answer their question?
   - **usability**: can they use it without help?
   - **feasibility**: can it be built within the appetite, with the data and the API that exist? Who owns what is missing?
   - **viability**: does it work for the business (content to write, support load, legal, cost)?
   Name the **riskiest assumption**: the one that is both uncertain and fatal if wrong.
5. **No-gos and rabbit holes.** What the solution deliberately does not do, and the details that could swallow the appetite, each with the way around it.
6. **Test first, or ship first.** Decide, and write the reason:
   - cheap to build and easy to undo (behind a flag, for a small group): go to `ship-and-learn`, and let real use test the assumption;
   - uncertain value or costly build: test the riskiest assumption first with `user-test-protocol`, on the sketch or a prototype.
   Done when the decision and its reason are written.

Template: [assets/template.md](assets/template.md). Save the pitch as `docs/product/pitch-<topic>.md`.

## Mistakes, and what to do instead

- One option, presented as the solution. Sketch three, then choose.
- A pixel-perfect mock before the journey. Write the path first; polish comes in the build.
- Calling it feasible without checking the API. Name the data each step needs and who owns it.
- Risks listed with no ranking. Name the single riskiest assumption.
- Scope that grows to fit the work. Cut to the appetite; what does not fit becomes a no-go or a later option.

## Checklist

- [ ] Three options that differ in kind, one chosen, the others' loss explained.
- [ ] The journey runs from arrival to the moment value exists.
- [ ] Each of the four risks has evidence or "unknown"; the riskiest assumption is named.
- [ ] No-gos and rabbit holes are written, with the way around each rabbit hole.
- [ ] The test-first or ship-first decision is written with its reason.

## Worked example (anonymised, November 2026)

Platform for technical challenges. Target: a newcomer cannot tell within 30 seconds what to hand in, how it is scored and whether special hardware is needed. Appetite: one weekend.

- Options: (a) a FAQ block at the top of every challenge; (b) the key facts in the page header ("runs on your laptop", one sentence on scoring), the take-part steps beside the page, term previews on first use; (c) a guided tour on first visit.
- Chosen: (b), because it answers the five test questions where the eye lands. (a) repeats the same text on every challenge and ages badly; (c) pushes help on people who did not ask.
- Journey: list, challenge, track, take part, send with the command line, follow the status, see the rank. On a phone, the action comes first, then the content, then the facts.
- Risks: value, does a scoring sentence really answer question 3 [unknown]; usability, term previews must work by touch [checked in the design system]; feasibility, the API has no field for the scoring explanation, so one is proposed to the server team; viability, each host has to write that sentence.
- Riskiest assumption: one plain sentence is enough to explain the scoring.
- No-gos: no tour, no modal, no advanced visualisation page.
- Decision: test first, because the explanation fields are a proposal to another team and value is uncertain.

## Next step

Test the riskiest assumption with `user-test-protocol`, or ship it behind a flag with `ship-and-learn`.
