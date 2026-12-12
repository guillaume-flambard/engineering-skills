---
name: hand-off-to-human
description: "Write a short review packet for a person approving a change made by a coding agent, so they never have to reconstruct the session: what changed and why, preserved and changed behaviour, the files that matter in review order, risks, what was verified and what was not, decisions taken for them, and the few things they should look at themselves. Use after any non-trivial change, before ending a session, before asking for a merge, or when someone asks \"what did you actually change?\"."
license: MIT
---

# Hand off to a human: a packet, not a transcript

A person reviewing an agent's work should be able to approve it in five minutes, or know exactly what to question in ten, without reading the session. This skill writes that packet. It feeds a code review; it does not replace one.

## Inputs

- The diff, the commands run and their results.
- The request and its acceptance criteria, and the decision log if the project has one.
- What was not done or not verified.

## Steps

1. **What changed.** One paragraph, and the three files that carry the change.
2. **Why.** The problem solved, in one paragraph, in the user's or the ticket's words. If nobody stated it, write "not stated" rather than guessing.
3. **Behaviour.** What is intentionally different, and what is preserved. "Preserved" counts only when a test or a check shows it; otherwise write "expected unchanged, not checked". A behaviour you cannot explain (a setting the change ignores, an edge it skips) is a question for the reader, never a decision you present as made.
4. **Files that matter**, in the order to review them, with a line or function hint for each.
5. **Risks.** What could break, where, and how likely. When there is no real risk, say so in one line; do not invent one.
6. **Verification.** The commands run and their results, then what was **not** verified, labelled as such. For a user interface, the not-verified list names the known accessibility problems and the areas nobody tested, and a person reads it before release (GOV.UK publishes the same list as an accessibility statement). Every claim points to something the reader can rerun: a command, a test name, a diff range.
7. **Decisions taken for the reader**: only choices actually made during the work, each with the alternative set aside, one line each ("chose X over Y because Z"). This stops the next agent from proposing Y again. Open questions go to step 8, not here.
8. **What to look at yourself**: two to five things only a person can judge (a wording, a migration on real data, a visual).
9. **If the work continues**, point to saved notes or the decision log, never to the conversation.

Done when every section is filled or says "none", and the reader could rerun every verification listed.

Template: [assets/template.md](assets/template.md).

## Writing the document

- Written for a sceptical reader with little context: boring and verifiable beats convincing.
- Plain words, short sections, no copy of the plan.
- Unverified claims are labelled unverified, never dropped.

## Mistakes, and what to do instead

- Pasting the plan or the transcript. Write the packet; link the rest.
- "Trust me" claims. Point each one to a command or a test.
- Hiding a contract you touched (an API, a schema, a public behaviour). Put it in Behaviour and Risks.
- Inflating risks to look careful. Name the real ones, or say there are none.
- Leaving out what was not verified. It is the section the reviewer needs most.
- "Unchanged" with nothing behind it, a guessed reason, or a library called "widely used". Say what was checked, or label it not checked.
- Turning an unexplained behaviour into a decision. Ask the reader.

## Ready for the next step when

- [ ] Every section is filled or says "none".
- [ ] Every verification can be rerun from what is written.
- [ ] What was not verified is listed.
- [ ] The reader has two to five concrete things to look at.

## Worked example

A change adding CSV export to an orders table. What changed: an Export button and a streaming endpoint; files `OrdersTable.tsx`, `export.ts`, `export.test.ts`. Behaviour: filters and sorting unchanged; the export follows the current filters. Risks: large exports hold a database connection for the whole stream (likely above 100,000 rows). Verified: `pnpm test export` (12 passed), a 50,000-row export in 3.1 s locally. Not verified: Excel's handling of non-ASCII names. Decision: streaming over a background job, because exports are rare and a job queue does not exist yet. Look at: the column names, and one export opened in Excel.

## Next step

None: the person reviews. If they ask for changes, the next session starts from this packet.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/hand-off-to-human/](../../evals/hand-off-to-human/).
