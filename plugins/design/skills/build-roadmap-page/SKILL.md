---
name: build-roadmap-page
description: Turn a specification, a quote, a brief or a statement of work into a one-file interactive roadmap page (lots and dependencies, scope in and out, each step's what, how, why, for whom, proof of done and risks, milestones with who decides what, and leads for the next quote), every element tagged with its source, then verify it at every width, in light and dark, and by keyboard. Use when asked for a roadmap, a mission plan or a visual summary of what a document expects, including from a confidential document through a summary.
license: MIT
---

# Build a roadmap page: what the document expects, seen at once

One HTML file, no build, no external resource: a reader opens it and sees at once what is expected, when, from whom, and how each step is proven finished. The complete example is [examples/roadmap-mediatheque.html](examples/roadmap-mediatheque.html), built from the fictional brief [examples/brief-mediatheque.md](examples/brief-mediatheque.md): read both before writing. The page is the example with its `ROADMAP` and `UI` objects replaced.

## Inputs

- The source: a specification, a quote, a brief or a statement of work. Several sources (a brief and the quote that answers it) are fine; give each a short name.
- The reader, and their language: the page is written in it, in plain words.
- The time scale the source uses: days, weeks or quarters.
- What must stay out: prices, personal data, internal names, anything the source's owner has not cleared.
- **Confidential source.** When the original must not pass through an AI tool (an agreement, a client rule), work only from a summary the person writes in their own words, with their own section numbers, plus anything already public. Never ask for the original, never paste it, never quote it; cite the summary's sections. The page stays a local file unless the person decides otherwise.

## Steps

1. **Number the source.** Every element of the page will cite where it comes from, so each section or paragraph needs a reference (`§3.2`). Where the source has none (a section whose sentences are not numbered, a quote, a mail), number them in the summary or in a working copy (`§4.1`, `§4.2`). Done when any sentence of the source can be pointed to by a reference.
2. **Extract, and trace every element.** Fill the sheet in [assets/template.md](assets/template.md): the one-sentence verdict, the time scale, the actors, the lots, the steps, the milestones, the scope in and out, the leads for later. Each element carries one `src`:
   - `doc:§3.2` when the source says it;
   - `inferred:<why>` when you deduce it, with the reason in a few words;
   - `check:<question>` when the source is silent and the page needs it: the question to ask, never a guessed answer.
   A step has six fields: what, how, why, for whom, **done when** (an observable proof: a test that passes, a document signed, a file delivered, never "finished" or "validated" alone) and risks, each risk with what to do about it. A field can carry its own `src` when it differs from the step's. A step that serves several lots goes in a shared lot ("Socle commun" in the example), tagged `inferred:`. A milestone is one actor's decision or validation, at one point in time, tied to the step it unblocks. A lead for later says why it matters and either its source or the question that would let you price it. Done when every row of the sheet has a `src`, and every `check:` holds a question someone can answer.
3. **Build the page from the example.** Copy [examples/roadmap-mediatheque.html](examples/roadmap-mediatheque.html), replace `ROADMAP` with the sheet and `UI` with the reader's language (`UI.lang`, `UI.colon` for the colon spacing), and translate the one `<noscript>` line; leave the code alone unless the mission needs something it lacks. Each lot has a `short` name for its filter button. What the page already does, and what each part is for:
   - a verdict sentence and a few counts, including the decisions expected and the points to check;
   - a timeline, one bar per step on the source's scale (`scale.count`, `scale.short`, `scale.long`), arrows from each step to the steps that wait for it, diamonds and dots for decisions and validations; hovering or focusing a bar lights its chain;
   - a detail list in two views, by time or by lot, each step a native `<details>` that opens on click, Enter or from its bar;
   - filters by lot and by actor, an expand-all button, the state kept in the URL (`?view=lot&lot=L1&actor=dpo`) so a filtered view can be sent as a link;
   - scope in and out, who decides what and when, every `check:` gathered into one list (the agenda of the kickoff meeting), and the leads for later;
   - a data check on every load: an element without a valid `src`, a `check:` that is not a question, an unknown lot or actor, a step that starts before what it waits for, or a dependency cycle shows a red banner and a console error. The footer says when the check found nothing.
   Add nothing for decoration: no animation, no illustration, no icon set, no web font. Done when the page opens with no red banner.
4. **Read it as the reader.** From the top only: can they say what is expected, by when, and what they must decide? Is every proof of done observable? Does the questions list hold everything that blocks the start? Fix the sheet, not the code. Done when the verdict, the timeline and the questions list answer those three questions without opening a step.
5. **Verify before sending.**
   1. Serve the folder (`python3 -m http.server 8791 --bind 127.0.0.1`; pick a free port, another server may hold the usual one).
   2. Run [scripts/verify-roadmap.mjs](scripts/verify-roadmap.mjs) from a folder where `playwright` is installed: `node verify-roadmap.mjs http://127.0.0.1:8791/<page>.html captures`. It checks the data check, console errors, overflow from 320 to 1440 px, contrast at 375, 768, 1024 and 1440 px in light and dark (with `craft-ui`'s `ui-check.js`), touch targets, keyboard reach and focus rings, Enter on a bar, every filter, and one arrow per visible dependency. It exits 1 on any failure.
   3. Look at every capture it saves (four widths in two themes, and the lot view fully open at 375 and 1440 px). Tall captures are easier to read in slices.
   4. Reread every sentence against its source reference.
   5. If the page will be printed, print it to PDF and look at every page: no step, card or list item cut between two pages, no heading alone at the bottom. Steps print open; the timeline prints without its arrows, which are measured on the screen layout.
   Done when the script passes, every capture has been looked at, and every defect is fixed or named.

## Writing the page

- Plain words in the reader's language; explain an acronym the first time.
- One idea per sentence. A step title is a noun phrase the reader would use ("Recette et mise en ligne").
- Names only in their role in the mission; nothing confidential.

## Mistakes, and what to do instead

- A gap filled with a plausible fact. Write `check:` with the question.
- "Done when validated". Name the observable proof: who signs what, which test passes.
- A deduction presented as the source's word. Tag it `inferred:` with its reason.
- Text written into the HTML. Keep every word in `ROADMAP` or `UI`.
- A screenshot at one width. Run the script, then look at every capture.
- The original of a confidential document pasted "just to extract". Work from the summary.

## Ready for the next step when

- [ ] Every element carries `doc:`, `inferred:` or `check:`; every `check:` is a question.
- [ ] Every step has an observable proof of done and its risks with what to do about each.
- [ ] Every milestone names one actor, one point in time and the step it unblocks.
- [ ] The page shows no red banner; the verify script passes; every capture has been looked at.
- [ ] What was not checked (a real screen reader, Safari, print) is named in the report.

## Worked example

[examples/roadmap-mediatheque.html](examples/roadmap-mediatheque.html): a fictional city library wants online reservations and notices in six weeks, two lots, six decisions, two points to check. Its first verify run failed on real defects: a missing favicon logged a console error, lines of 98 characters in the open steps, dependency links 17 px tall on a phone. Looking at the captures found three more the script could not: the "show all" button visible with no filter (a `display` rule beat `hidden`), the same question listed twice, and at 375 px the open sign alone on its line and arrows crossing step names. A fresh agent then followed the skill on another fictional brief (the eval case) and found five more: two milestones of the same week drawn on top of each other, one-week bars too narrow to tap over eight weeks, a `check:` that was not a question, the French colon spacing and the lot button names hard-coded. All were fixed, then the script passed and the captures were looked at again.

## Next step

Send the file; it needs no internet. Before the next quote, the leads for later and the questions list are the starting point.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/build-roadmap-page/](../../evals/build-roadmap-page/).
