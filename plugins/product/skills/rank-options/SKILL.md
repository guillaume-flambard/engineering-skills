---
name: rank-options
description: Order product options or a backlog against one outcome, with the four RICE questions (reach, impact, confidence, effort) answered from evidence instead of invented numbers, an appetite for each option kept, and the facts that would change the order. Use when choosing what to build first, ranking a backlog, comparing options, or asked "why this before that".
license: MIT
---

# Prioritization: order options against one outcome, without inventing numbers

RICE (Sean McBride, Intercom) asks four useful questions: who is reached, what effect, how sure, how much work. Its formula only means something with real numbers. Without them, answer the four questions **in words, with evidence**, rank against the outcome, and say what would flip the order.

Two rules from the discovery literature frame it. Choose the **problem** by the outcome, not by effort (Teresa Torres): that choice belongs to `frame-problem`. Effort enters here, when comparing **ways** to address problems, through an **appetite** (Shape Up).

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The options: the candidates from `frame-problem`, or an existing backlog.
- The outcome or the period's goal ("more free writers become paying").
- The data actually read: usage, tickets, logs, sales notes. Missing data is written down, never filled in.

## Steps

1. **List the options.** Add the ones people forget: "do nothing", what is already done, a bug that hurts the outcome, what belongs to another team (server, content, support).
2. **Tie each option to the outcome.** One line: how it would move the outcome, or "does not touch it". An option that does not touch the outcome is ranked last or dropped, however popular.
3. **Answer the four questions for each option**, each with its evidence:
   - **Reach**: who meets it, as a named segment ("writers importing from another tool"). A number only if it was read, with its source.
   - **Impact**: how much it moves the outcome for each person reached, tied to the evidence (tickets, churn reasons, stalled deals). Upvotes and competitor launches are weak evidence of impact.
   - **Confidence**: high, medium or low, with the reason (measured, several independent signals, one anecdote, nothing). Intercom maps these to 100%, 80% and 50% when computing a score.
   - **Effort**: small, medium or large, with what makes it large (with coding agents, often checking and reverting the change, not writing it), and **who owns the truth** (a fact the server owns is not fixed in the page).
   Done when every cell has its evidence or reads "unknown".
4. **Decide.** One decision per option: "first", "next", "test first", "proposed to <team>", "dropped". Default rules, to state when you depart from them:
   - touches the outcome, high confidence, small or medium effort: first;
   - touches the outcome but low confidence: test first, with the cheapest test that raises confidence (a fake door, five interviews, a prototype), before any large build;
   - large effort and low confidence (often someone's favourite idea): not now, and say so plainly with the evidence;
   - truth owned elsewhere: a proposal to its owner.
   When real numbers exist for all four questions, compute RICE (reach × impact × confidence / effort), cite each source, keep the word table beside it, and check the result against judgement.
5. **Appetite.** For each option kept, how much time it is worth, decided before any estimate ("three days", "two weeks"). It bounds the solution in `shape-solution`. It is a budget, not a guess at a deadline.
6. **What would change the order.** For the top two or three, one observable fact that would flip it, with a number ("if more than 10 of 50 writers who import hit an error"). That fact becomes a question for a test or a measure.
7. **Drop, do not hoard.** What is dropped is written with its reason and leaves the list. An important idea will come back with new evidence (Shape Up keeps no backlog for this reason).

**Log the decision.** Append one entry to `docs/decision-log.md` (create it if missing): the decision, its evidence tagged [read], [inferred] or [not verified], what would change it, and whether the gate below is met.

Template: [assets/template.md](assets/template.md). Save as `docs/product/prioritization.md`.

## Writing the document

- Plain words. The reader knows none of the method's terms: say "the details that could eat the time" rather than "rabbit holes", or explain a term once where it first appears. Name no skill or step of this method in the document.
- Short. Leave out empty rows, columns full of "unknown" and sections with nothing in them. Tag facts once, in the evidence list, not on every line.
- Few guesses. Put a number only on thresholds that decide something, mark each "(guess)", and fix it before results come in. Two or three guesses per document is plenty; more means the data step comes first.
- A general claim (a benchmark, a habit of users, a cost) carries its source or "(assumption)". Use only facts from the context, and never invent an example detail.
- Sized for one product engineer unless the context names a team.
- The final message gives the decision, the next action and what is still open, in a few lines. It does not repeat the document or offer to write another one.

## Mistakes, and what to do instead

- A reach of "10,000 users" out of nowhere. Write the segment and "volume unknown".
- Impact scored 3, 2 or 1 with no link to the outcome. Say how it moves the outcome.
- Ranking by upvotes or by what a competitor shipped. Weigh them as weak evidence.
- Ranking by taste, then filling the table to justify it. Fill the table, then decide.
- Letting a large, uncertain idea through because someone senior wants it. Rank it on evidence and propose the cheap test.
- Keeping every dropped idea "just in case". Drop it with its reason.

## Ready for the next step when

- [ ] "Do nothing", bugs and options already done are in the table.
- [ ] Every option is tied to the outcome in one line.
- [ ] Every cell has its evidence or reads "unknown"; no number without a source.
- [ ] Every option has a decision; uncertain ones have a cheap test.
- [ ] Every option kept has an appetite.
- [ ] The top options each have a fact that would flip the order; dropped options have a reason.
- [ ] The problem brief's gate is met for the problems ranked here, or the gap is written.
- [ ] The decision is logged.

## Worked example (anonymised, November 2026)

A platform for technical challenges, traffic unknown. Outcome: newcomers reach a first scored solution.

| Option | Outcome link | Reach | Impact | Confidence | Effort | Decision | Appetite |
|---|---|---|---|---|---|---|---|
| Explain the scoring | answers what stops people starting | every visitor of an automatic challenge | high: answers test question 3 | high: read in code and page | medium: a field to propose | first | 2 days |
| Say a laptop is enough | same | every visitor | high: question 4 | high: three challenges read | small | first | half a day |
| Advanced visualisation page | none for newcomers | unknown | none | low | large | dropped: no evidence | |
| One date across the pages | removes a contradiction | every visitor | medium: question 5 | high | small, but the server owns the date | proposed to the server team | |

What would change the order: a test where most people already answer question 4 would move the laptop line down.

## Next step

Shape the first option within its appetite with `shape-solution`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/rank-options/](../../evals/rank-options/).
