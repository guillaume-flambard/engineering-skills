---
name: user-test-protocol
description: Plan and run a 10-minute user test with 3 people: questions about what they actually did (Mom Test rule), a think-aloud task, and a pass/fail criterion written before the test that would change course. Use when a product claim is "not validated", before or after shipping a change, or when asked for a usability test, a user interview script or validation with real users.
license: MIT
---

# User test protocol: 10 minutes, 3 people, a criterion written first

Automated tests prove the product works. Only people prove it is understood. Three people are enough to find the main blockers; they are not enough to measure a rate (Nielsen Norman Group: small rounds, repeated, beat one large study). This test checks a **solution**, with a think-aloud task; finding the problem itself is the interviews of `problem-brief`.

## Inputs

- The testable problem and its problem test (`problem-brief`).
- The riskiest assumption and the sketch to show (`shape-solution`).
- The facts that would flip the order (`prioritization`).
- Two versions to show when possible: the current one and the new one.
- Three people who resemble the target user.

## Steps

1. **The decision.** Write the decision the test settles, usually whether the riskiest assumption of `shape-solution` holds, then the **change-of-course criterion**, before any session: "we change course if <observation> for at least 2 people out of 3". Done when the criterion is dated and can no longer move afterwards.
2. **Recruit.** Three people close to the target user, outside the project team. If the target is new to the domain, no experts. Two screening questions about what they already do ("When did you last write code?"). Ask consent for note-taking; keep a first name or a number, nothing more.
3. **The script, 10 minutes.**
   - **0 to 2 min, context: what they did.** A short warm-up about the past, under the Mom Test rule (Rob Fitzpatrick): "The last time you <did X>, how did it go? What got in the way? What did you do next?". Past facts tell the truth; intentions and compliments do not.
   - **2 to 5 min, the problem test.** Show the page for the planned time, take it away, ask the closed questions. With two versions, show the current one then the new one, and swap the order for the next person.
   - **5 to 9 min, the think-aloud task.** A real task ("Send a solution"). The person thinks aloud. Do not help, do not point. Neutral prompts only: "What are you looking for?", "What did you expect to see?".
   - **9 to 10 min, the end.** "What made you hesitate?", then thanks.
4. **Take notes during the session**, one grid per person: right answers, time, where the task got stuck, exact quotes, gaps between what they say and what they do. The observed gesture beats the comment.
5. **Read and decide.** Compare with the criterion from step 1. A blocker seen in 2 people out of 3 is real; seen in one, it is a lead to recheck. Write the decision (keep, change, retest) and update the problem brief and the prioritization.

Template: [assets/template.md](assets/template.md). Save it as `docs/product/user-test-<date>.md`.

## Mistakes, and what to do instead

- "Would you use...?", "Do you like it?". Ask what the person did last time.
- Explaining the page before the test. Show, stay quiet, watch.
- Helping when the person is stuck. Note where: that is the result.
- Testing on project colleagues. Recruit outside the team.
- Announcing "67% understand" from three people. Say "2 people out of 3" and what they did.
- Writing the criterion after seeing results. Date it before the first session.

## Checklist

- [ ] The decision and the change-of-course criterion are written and dated before the first session.
- [ ] Three people recruited outside the team, consent asked, no personal data kept.
- [ ] The script holds no hypothetical question.
- [ ] One grid filled per person, with exact quotes.
- [ ] The final decision refers to the criterion and updates the brief and the prioritization.

## Worked example (anonymised, November 2026)

A platform for technical challenges. The only claim not validated: "a newcomer understands a challenge in 30 seconds".

- Three people who code but do not work in the challenge's field, ten minutes each, on the current page then on the new one.
- The five questions after 30 seconds, then "send a solution" aloud.
- Opening questions about what they did in their last contest or graded exercise.
- Criterion: we change course if the scoring explanation does not get question 3 right, or if people still look for special hardware.

## Next step

Decide how the result will be tracked once real users arrive, with `metrics-plan`.
