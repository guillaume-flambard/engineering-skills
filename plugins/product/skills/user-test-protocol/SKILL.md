---
name: user-test-protocol
description: Plan, run and read a small moderated usability test of a prototype or a new version: a decision and a pass criterion written first, five people per round (three if another round follows), realistic tasks, think-aloud, a moderator who does not help, and a decision to keep, change or retest. Use when a design or claim is "not validated", before switching to a redesign, or when asked for a usability test, a user test plan or a session script.
license: MIT
---

# User test protocol: one small round, a criterion written first

Automated tests prove the product works. Watching people use it shows whether they understand it. A small round finds most of the big problems: about five people per round find around 85% of them, three people around two thirds, which is fine only if another round follows (Nielsen Norman Group, and their advice: many small rounds beat one big study). A round finds problems; it does not measure a rate.

This tests a **solution**. Finding the problem is the interviews of `problem-brief`. A good reaction to a polished prototype does not prove people want it (Marty Cagan); value is proved by what people do, not by what they say in a test.

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The riskiest assumption and the prototype or version to show (`shape-solution`).
- The problem test (`problem-brief`), if it applies.
- The current version, when comparing old and new.

## Steps

1. **Decision and criterion.** Write the decision the round settles, then the pass criterion, before the first session: "we keep the design if at least 4 of 5 people complete <task> without help", "we change course if <observation> for 2 people or more". Done when the criterion is dated.
2. **Recruit.** Five people who match the real users and have the real goal (a recent customer, someone who ordered last month), outside the team, no friends or staff. With clearly different user groups, three per group. Two screening questions about what they already do. Ask consent for notes or recording; keep a first name or a number only; say where notes and recordings are stored and when they are deleted.
3. **Write the tasks.** Two to four tasks that together cover the main path end to end and one change of mind or error (editing the cart, a wrong field), each one:
   - realistic: something they would really do, with specific details (a date, an item, an amount);
   - actionable: "order two loaves for Saturday", never "how would you order?";
   - free of clues: no step descriptions, no words copied from the interface's buttons.
4. **Run the session, 15 to 20 minutes.**
   - 2 minutes of context about their past: "The last time you <did this>, how did it go?". Past facts, not opinions.
   - The tasks, thinking aloud. Comparing two versions: show both, and swap the order for the next person.
   - The moderator talks only for a real question, an unclear comment, or a long stall. When unsure, count to ten in silence. Never answer or rescue: reply with an **echo** (repeat their last words as a question), a **boomerang** ("What do you think?") or a **Columbo** (start a question and let it trail off).
   - End: "What made you hesitate?"
5. **Note during the session**, one grid per person: task done or not, time, where it stuck, exact quotes, gaps between what they say and what they do. What they do beats what they say.
6. **Read and decide.** List the problems with how many people met each and how badly it blocked them. A problem met by two people or more is real; one person's is a lead to recheck. Compare with the criterion. Decide: keep, change and retest with a new round of three to five, or drop. Update the pitch and the priorities.

**Log the decision.** Append one entry to `docs/decision-log.md` (create it if missing): the decision, its evidence tagged [read], [inferred] or [not verified], what would change it, and whether the gate below is met.

Template: [assets/template.md](assets/template.md). Save as `docs/product/user-test-<date>.md`.

## Writing the document

- Plain words. The reader knows none of the method's terms: say "the details that could eat the time" rather than "rabbit holes", or explain a term once where it first appears. Name no skill or step of this method in the document.
- Short. Leave out empty rows, columns full of "unknown" and sections with nothing in them. Tag facts once, in the evidence list, not on every line.
- Few guesses. Put a number only on thresholds that decide something, mark each "(guess)", and fix it before results come in. Two or three guesses per document is plenty; more means the data step comes first.
- A general claim (a benchmark, a habit of users, a cost) carries its source or "(assumption)". Use only facts from the context, and never invent an example detail.
- Sized for one product engineer unless the context names a team.
- The final message gives the decision, the next action and what is still open, in a few lines. It does not repeat the document or offer to write another one.

## Mistakes, and what to do instead

- "Would you use this?", "Do you like it?". Give a task and watch.
- Tasks that give the path away ("click Checkout, then..."). State the goal, not the steps.
- Explaining or rescuing. Echo, boomerang, or wait.
- Testing on colleagues or friends. Recruit people with the real goal.
- "67% understand" from three people. Say "2 of 3 completed it" and describe what happened.
- Writing the criterion after the sessions. Date it before the first one.
- One round, then done. Fix and run a second small round.

## Ready for the next step when

- [ ] Decision and pass criterion written and dated before the first session.
- [ ] Five people (or three per group, or three with a second round planned) with the real goal, outside the team; consent asked.
- [ ] Tasks are realistic, actionable and free of interface words.
- [ ] The moderator script holds no help and no hypothetical question.
- [ ] One grid per person, with exact quotes.
- [ ] Problems listed with how many met them; the decision refers to the criterion; a next round is planned when something changed.
- [ ] The decision is logged, with the criterion and the result side by side.

## Worked example (anonymised, November 2026)

A platform for technical challenges. Riskiest assumption: one plain sentence explains how a challenge is scored.

- Criterion, written first: we keep the header design if at least 4 of 5 newcomers answer the scoring question right after 30 seconds, and nobody looks for special hardware.
- Recruited: five developers who code but have not worked in the challenge's field, none from the team.
- Tasks: "You have this evening free. Find out if you can take part in this challenge from your laptop." and "Send a first solution."
- Old and new pages shown to each, in alternating order.

## Next step

Plan how the result will be tracked with real users, with `metrics-plan`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/user-test-protocol/](../../evals/user-test-protocol/).
