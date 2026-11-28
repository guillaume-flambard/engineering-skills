---
name: prioritization
description: Order product options or features with the four RICE questions (reach, impact, confidence, effort) without inventing numbers when data is missing, and state what would change the order. Use when choosing what to build first, ranking a backlog, comparing options, or asked "why this before that".
license: MIT
---

# Prioritization: order options without inventing numbers

RICE (Sean McBride, Intercom) asks four good questions: who is reached, what effect, how confident, how much effort. Its formula only means something with real numbers. Without them, answer the four questions **in words, with evidence**, and say what would flip the order.

## Inputs

- The options, usually the blocker, feature, scenario table from `problem-brief`.
- The success criterion: the problem test or the value number.
- The data actually read (traffic, tickets, usage). Missing data is written down, never filled in.

## Steps

1. **List the options.** Add the ones people forget: "do nothing", what is already done, what belongs to another team (server, content, support).
2. **Answer the four questions for each option**, each answer with its evidence:
   - **Reach**: who meets it, as a named segment ("every visitor of a challenge", "people who already sent one"). A number only if it was read, with its source.
   - **Impact**: which point of the success criterion it moves ("answers question 3"). An option that does not touch the criterion says so.
   - **Confidence**: high, medium or low, with the reason (read in the code, inferred from a page, nothing). Never a percentage without a measure.
   - **Effort**: small, medium or large, with what makes it large, and **who owns the truth** (a date that belongs to the server is not fixed in the page).
   Done when every cell has its evidence or reads "unknown".
   For each option kept, set an **appetite** (Shape Up, Basecamp): how much time it is worth, decided before any estimate ("two days", "one week"). The appetite bounds the solution in `shape-solution`; it is not a deadline guess.
3. **Decide.** One decision per option: "first", "next", "not now", "proposed to <team>". Default rules, to state when you depart from them:
   - wide reach, impact on the criterion, high confidence, small or medium effort: first;
   - low confidence and large effort: not now, or first a cheap test that raises confidence;
   - truth owned elsewhere: a proposal to its owner, not a local patch.
   When real numbers exist for all four questions, compute the RICE score (reach × impact × confidence / effort) citing each source, and keep the word table beside it.
4. **What would change the order.** For the top two or three options, one observable fact that would flip it ("if most visitors already answer question 4, the laptop line moves down"). That fact becomes a question for `user-test-protocol` or a measure for `metrics-plan`.
5. **Write down what you drop.** What you are not doing, and why, one line each.

Template: [assets/template.md](assets/template.md). Save it as `docs/product/prioritization.md`.

## Mistakes, and what to do instead

- A reach of "10,000 users" out of nowhere. Write the segment and "volume unknown".
- Impact scored 3, 2 or 1 with no criterion. Tie it to a test question or to the value number.
- "80% confidence". Say where the confidence comes from.
- Ranking by taste, then filling the table to justify it. Fill the table first, decide after.
- Patching in the page a fact the server owns. Propose the change to its owner.

## Checklist

- [ ] "Do nothing" and the options already done are in the table.
- [ ] Every cell has its evidence or reads "unknown"; no number without a source.
- [ ] Every option has a decision, and every option kept has an appetite.
- [ ] The top options each have a fact that would flip the order.
- [ ] What is dropped is written down.

## Worked example (anonymised, November 2026)

A platform for technical challenges, traffic unknown. Excerpt:

| Option | Reach | Impact on the 30-second test | Confidence | Effort | Decision |
|---|---|---|---|---|---|
| Explain the scoring | every visitor of an automatic challenge | answers question 3 | high: read in code and page | medium: a field to propose | first |
| Say a laptop is enough | every visitor | answers question 4 | high: three challenges read | small | first |
| Advanced visualisation page | unknown | none | low: no data in the mock | large | not now |
| One date across the pages | every visitor | answers question 5 | high | small, but the server owns the truth | status field proposed to the server team |

What would change the order: a test where question 4 is already answered by most people would move the laptop line down; a forum full of "how is this scored" would confirm the first row.

## Next step

Design the first option within its appetite with `shape-solution`.
