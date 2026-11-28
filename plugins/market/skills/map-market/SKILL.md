---
name: map-market
description: Map the real competitive set of a product before positioning or writing comparisons, including the invisible competitors (spreadsheets, internal scripts, open source, what the big platforms ship anyway, and doing nothing), with each row sourced and the cost of doing nothing estimated. Use when entering a category, preparing a landing page or a comparison page, deciding what to differentiate against, or asked "who are our competitors?".
license: MIT
---

# Map the market: the honest competitive set

The real alternative to a product is often not a startup: it is a spreadsheet, a script, a feature the big platform will ship anyway, or doing nothing. A market map that lists only look-alike startups leads to positioning against the wrong enemy. This skill builds the honest set, with sources.

## Inputs

- The product and the problem it solves, in the buyer's words.
- The segment, and what you already know about how buyers solve the problem today.

## Steps

1. **Start from today's behaviour**: what do buyers use now to solve this problem without your product? Ask, read reviews and forums, look at job posts that mention the task. Done when you can name at least three things people do today.
2. **Fill the six groups**:
   - **incumbents**: established products in or next to the category;
   - **startups**: the newer, visible players;
   - **open source**: what a technical buyer could run or adapt;
   - **do it yourself**: internal scripts, spreadsheets, prompt files, a shared document;
   - **platform-native**: what the operating system, the browser, the cloud or the office suite ships or will ship;
   - **do nothing**: living with the problem.
3. **One row per alternative**: a one-line positioning in its own words, the pricing model, how it reaches buyers, its most visible weakness, and what it must not break to keep its customers. Every weakness cites a source; an unsourced weakness leaves the table.
4. **Price doing nothing**: what living with the problem costs (time, errors, risk). If doing nothing is cheap, the demand story is weak, and that is a finding, not a failure.
5. **Name the implication**: where a wedge exists, or that the category is muddy. Use the words buyers use for the category, not your own.
6. **Date it.** Markets move: a new API, an acquisition or a pricing change makes the map stale. Update it when `watch-competitors` reports a material change.

Template: [assets/template.md](assets/template.md). Keep it apart from messaging: the map is evidence, not a pitch.

## Writing the document

- Every row and every weakness has a source and a date.
- The buyers' words for the category; no marketing adjectives.
- Short: one row per alternative, one paragraph of implication.

## Mistakes, and what to do instead

- Listing only startups that look like you. Fill all six groups, do nothing included.
- Weaknesses from memory or from a competitor's critics. Cite a source, or drop it.
- Mixing positioning copy into the map. Keep the map as evidence; write messaging elsewhere.
- A map made once. Date it and update it on material changes.

## Ready for the next step when

- [ ] Today's behaviour is described from evidence.
- [ ] All six groups are filled, or marked empty with a reason.
- [ ] Every row has positioning, pricing, reach, a sourced weakness and what it must not break.
- [ ] The cost of doing nothing is estimated, and the implication is written.

## Worked example (illustration)

A tool that summarises support threads for small helpdesk teams. Today's behaviour: agents scroll the thread, or paste it into a general chat assistant. Groups: two helpdesk suites with built-in summaries (incumbents, platform-native), one open-source summariser, a general chat assistant (do it yourself), and doing nothing (about two minutes per long thread, from five interviews). Implication: built-in summaries already exist in the suites, so the wedge is not "summaries" but accuracy on long, multilingual threads, which reviews of the suites complain about [read: two review sites, November]. Weak spot of the map: pricing of one suite is quote-only (unknown).

## Next step

Take the gap you found to `verify-evidence`, or to `frame-problem` (product family) if it is already verified.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/map-market/](../../evals/map-market/).
