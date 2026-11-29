---
name: frame-problem
description: Turn a business need or a feature request into a testable user problem before any code, from evidence and past-behaviour interviews. Use when a project starts from a vague need or a requested feature ("we need a mobile app", "users don't engage"), when asked for product discovery, customer interviews, a problem statement or "why are we building this", or before specifying features.
license: MIT
---

# Problem brief: from a request to a testable problem

The brief says **who** is stuck, **at which moment**, **on what**, what they do today instead, and how we will see it fixed. A requested feature is a solution; the brief finds the problem under it.

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The need as it arrives: a client request, a founder's idea, a ticket, a competitor's launch.
- The primary sources you can reach: the live product, the code, analytics, support tickets, sales notes, the forum.
- People you can talk to this week. What is out of reach (no account, private data) is written down, never guessed.

## Steps

1. **Outcome.** Write who gets value and under which condition: "X is worth something to Y only if Z". Then name one **product outcome**: a change in what users do in the product that should lead the business result (Teresa Torres). Not a business result you cannot move directly (revenue), not the adoption of one feature ("people use the app"). Done when the outcome is a user behaviour you could count.
2. **Evidence.** Read the primary sources. Turn counts into rates (per user, per session) before comparing them. Every fact carries a tag:
   - **[read]** with its source (URL, file, line, date read);
   - **[inferred]** with the reasoning in one line;
   - **[not verified]** with what is missing and who holds it.
   Tag facts once, in the evidence section, and refer to them elsewhere. Explain the biggest signal in the data (a gap between two rates, a drop), or write how it will be explained.
   Sort what users **ask for** (feature requests) from what they **struggle with** (problems). A request is a lead to dig under, not evidence of a need.
3. **Interviews.** Talk to three to five people who live the problem, before choosing anything. The rules (Rob Fitzpatrick's Mom Test, Torres' story-based interviewing):
   - ask about one specific past episode: "Tell me about the last time you..."; help them tell the whole story, step by step;
   - talk about their life, not your idea; never pitch; ask what they did, tried, paid, gave up;
   - compliments, "I usually" and "I would" are weak data: bring them back to a real instance;
   - when people switched tools or stopped, rebuild the timeline of that switch: what pushed them, what pulled them, what held them back (Bob Moesta's switch interview).
   Right after each one, write a **snapshot**: a quote, the story's key moments, the needs and pains heard. Note any **commitment** (time, a follow-up, a referral, money): a pleasant talk with no commitment proves little. A usability test, a sales call or a support call is not an interview. After several interviews, group them with `synthesize-interviews`.
4. **Opportunities and one target.** List the needs and pains the stories show (Torres calls them opportunities). Run the **solution-in-disguise test** on each: if there is only one way to address it, it is a solution; ask why until there are several. Pick **one target**, the one closest to the outcome, on how many people it touches and how much it matters to them. Do not judge effort here; effort comes with the solution. The others wait in the list. Done when the target and its reason are written.
5. **Baseline.** Write what people do today about the target (the workaround, the competitor, nothing). The solution will be judged against this baseline, not against an ideal (Shape Up).
6. **Problem.** One testable sentence: "A `<user>` who `<situation>` cannot `<action or answer>` within `<threshold>`." It names a real person, a moment, an observable failure and a threshold. It contains no solution.
7. **Problem test.** How the problem is observed: what is shown or asked, three to five closed questions or a task, what counts as success. It runs before and after. Done when someone else could run it without you.
8. **Blocker, candidate, scenario table.** One row per blocker of the target, with one or more candidate features and the checkable scenario that would show it solved (a spec, a test, an acceptance criterion). A candidate with no blocker leaves the table; a blocker with no candidate stays, marked "open". These candidates are the options for `rank-options`.
9. **Still to prove.** Each [not verified], with the person or access that settles it.

**Log the decision.** Append one entry to `docs/decision-log.md` (create it if missing): the decision, its evidence tagged [read], [inferred] or [not verified], what would change it, and whether the gate below is met.

Template: [assets/template.md](assets/template.md). Save as `docs/product/problem-brief.md`.

## Writing the document

- Plain words. The reader knows none of the method's terms: say "the details that could eat the time" rather than "rabbit holes", or explain a term once where it first appears. Name no skill or step of this method in the document.
- Short. Leave out empty rows, columns full of "unknown" and sections with nothing in them. Tag facts once, in the evidence list, not on every line.
- Few guesses. Put a number only on thresholds that decide something, mark each "(guess)", and fix it before results come in. Two or three guesses per document is plenty; more means the data step comes first.
- A general claim (a benchmark, a habit of users, a cost) carries its source or "(assumption)". Use only facts from the context, and never invent an example detail.
- Sized for one product engineer unless the context names a team.
- The final message gives the decision, the next action and what is still open, in a few lines. It does not repeat the document or offer to write another one.

## Mistakes, and what to do instead

- Taking the request as the problem ("customers want a mobile app"). Find what they fail to do on mobile today.
- An invented persona. Describe the people you saw, read about, or interviewed.
- Comparing raw totals (sessions against invoices). Compare rates per user or per session.
- "Would you use it?" in an interview. Ask what happened last time.
- Choosing the target by what is quick to build. Choose by the outcome; effort comes later.
- Reacting to the latest ticket. Weigh it against the other stories.

## Ready for the next step when

- [ ] The product outcome is a user behaviour, not revenue or feature adoption.
- [ ] Every fact carries [read], [inferred] or [not verified]; requests and problems are sorted apart.
- [ ] Interviews followed the past-episode rule, each has a snapshot, commitments are noted.
- [ ] Each opportunity passed the solution-in-disguise test; one target is chosen without judging effort.
- [ ] The baseline is written.
- [ ] The problem is one sentence, with no solution and with a threshold; its test runs without the author.
- [ ] Every candidate in the table answers a blocker and points to a scenario.
- [ ] The decision is logged. Nothing is shaped or specified for the product until every box above is checked; a throwaway prototype built to learn about the problem is allowed before.

## Worked example (anonymised, November 2026)

A platform for technical challenges: companies publish a challenge, developers send a solution that is scored automatically.

- Need: a challenge is worth something to the company only if people send solutions that work [inferred]. Outcome: more newcomers reach a first scored solution.
- Evidence: the scoring rule lives only in the challenge's code, and on two challenges out of three the page text contradicts it [read: code and pages, 27/11]. No page says a laptop is enough, although every automatic challenge runs on one [read].
- Target: understanding a challenge before taking part, chosen over the forum and the submission follow-up because nothing else matters if people never start. Baseline: people read the code or ask on the forum.
- Problem: "A developer who opens a challenge cannot say, within 30 seconds, what to hand in, how it is scored and whether they need special hardware."
- Test: show the page for 30 seconds, ask five closed questions, count right answers, before and after.
- Table: "How am I scored?" leads to one plain sentence plus the exact rule plus a sample result; "Do I need hardware?" leads to a "runs on your laptop" line; each with its test scenarios.
- Not done in this case, and the brief says so: interviews. The next round starts with three developers who recently entered a contest.

## Next step

Rank the ways to address the target with `rank-options`, or go straight to `shape-solution` if there is only one candidate.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/frame-problem/](../../evals/frame-problem/).
