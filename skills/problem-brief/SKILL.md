---
name: problem-brief
description: Turn a business need into a testable user problem before any code. Use when a project starts from a vague need ("we need a page for X", "users don't engage"), when asked for product discovery, a problem statement or "why are we building this", or before specifying features.
license: MIT
---

# Problem brief: from a business need to a testable problem

The brief says **who** is stuck, **at which moment**, **on what**, and how we will see it fixed. Until the problem can be tested, no feature is justified.

## Inputs

- The need as it arrives: a client request, a job posting, a ticket, a hunch.
- The primary sources you can reach: the live product, the code, the docs, tickets, the forum, support, data.
- What is out of reach (no account, private data): write it down, never guess it.

## Steps

1. **Outcome.** Write the need in one sentence, then who gets value from it and under which condition: "X is worth something to Y only if Z". Name the result you want (an outcome, not a feature) and a first guess at the one number that would show it; `metrics-plan` sharpens it later. Done when the value condition and the outcome are named.
2. **Evidence.** Read the primary sources, and talk to users when you can. Interviews follow the Mom Test rules (Rob Fitzpatrick): talk about their life, not your idea; ask about specific past events ("the last time you..."); talk less. Compliments and "I would" answers are weak data. Every fact carries a tag:
   - **[read]** with its source (URL, file, line, date read);
   - **[inferred]** with the reasoning in one line;
   - **[not verified]** with what is missing to check it and who holds it.
   Done when every factual sentence of the brief carries a tag. A sentence without a tag is an opinion: tag it or cut it.
3. **One target.** List the blockers and pain points the evidence shows (Teresa Torres calls them opportunities). Pick one target, the one closest to the outcome, and write why. The other ones wait in the list.
4. **Problem.** For the target, one testable sentence: "A `<user>` who `<situation>` cannot `<action or answer>` within `<threshold>`." It names a real person (not an invented persona), a moment in the journey, an observable failure and a threshold. It contains no solution.
5. **Problem test.** Write how the problem is observed: what is shown or asked, for how long, three to five closed questions or a task, what counts as success. It runs before and after. Done when someone else could run it without you.
6. **Blocker, feature, scenario table.** One row per blocker of the target. Each feature answers a named blocker and points to a checkable scenario (spec, test, acceptance criterion). A feature with no blocker leaves the table. A blocker with no feature stays, marked "open".
7. **Still to prove.** List each [not verified] with the person or access that settles it.

Template: [assets/template.md](assets/template.md). Save the brief in the project, usually `docs/product/problem-brief.md`.

## Mistakes, and what to do instead

- A solution posing as a problem ("we lack a dashboard"). Write what the person fails to do.
- An invented persona. Describe the person you saw, read about, or can recruit.
- "We know users..." with no source. Tag it, or move it to [not verified].
- A problem with no threshold ("understand more easily"). Give a time, a number of right answers, a step reached.
- Trusting the page text when the code says otherwise. Real behaviour (code, API) beats prose, and the gap is evidence in itself.

## Checklist

- [ ] The value condition and the outcome are one sentence each.
- [ ] Every fact carries [read], [inferred] or [not verified], and every [read] has its source.
- [ ] One target is chosen, with its reason; the others are listed.
- [ ] The problem is one sentence, with no solution and with a threshold.
- [ ] Someone other than the author can run the problem test.
- [ ] Every feature in the table answers a blocker and points to a scenario.
- [ ] Every [not verified] names who or what settles it.

## Worked example (anonymised, November 2026)

A platform for technical challenges: companies publish a challenge, developers send a solution that is scored automatically.

- Need: a challenge is worth something to the company only if people send solutions that work [inferred]. Outcome: more newcomers reach a first scored solution.
- Evidence: the scoring rule exists only in the challenge's code, and on two challenges out of three the page text contradicts it [read: code and pages, 27/11]. No page says a laptop is enough, although every automatic challenge runs on one [read]. What a signed-in participant sees after sending: [not verified], no account.
- Target: understanding a challenge before taking part, chosen over the forum and the submission follow-up because nothing else matters if people never start.
- Problem: "A developer who opens a challenge cannot say, within 30 seconds, what to hand in, how it is scored and whether they need special hardware."
- Test: show the page for 30 seconds, ask five closed questions, count right answers, before and after.
- Table: "How am I scored?" leads to one plain sentence plus the exact rule plus a sample result, each with its test scenarios; "Do I need hardware?" leads to a "runs on your laptop" line; and so on.

## Next step

Rank the table's features with `prioritization`.
