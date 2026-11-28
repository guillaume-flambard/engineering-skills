# Decision log: challenge platform (anonymised example)

A real project from November 2026, anonymised: a platform where companies publish technical challenges and developers send solutions that are scored automatically. The entries follow the template in `plugins/product/skills/product-method/assets/decision-log.md`. Newest first.

Tags: **[read]** source cited, **[inferred]** reasoning given, **[not verified]** what is missing.

---

## 2026-11-28 · metrics-plan · Value metric is the share of newcomers with a first scored solution within 7 days

- **Decision:** read success on the share of newcomers whose first solution is scored within 7 days of their first visit; page events for viewing and copying the command, server events for upload and score.
- **Evidence:**
  - The public site already loads an analytics tool [read: its public bundle, 2026-11-27].
  - Solutions are sent from a command-line tool, so the browser never sees the upload [read: the platform's documentation].
  - Traffic per challenge is unknown; public leaderboards show only ten rows [not verified: needs the platform's own data].
- **Would change it:** if fewer than 50 newcomers a month reach a challenge (guess), switch from cohorts to watching individual sessions only.
- **Gate:** ready for release planning: yes, the plan exists.
- **Next:** ship-and-learn. File: docs/product/metrics-plan.md.
- **Replaces:** none.

## 2026-11-28 · shape-solution · Key facts in the header, steps beside the page, term previews; test before building

- **Decision:** option (b) of three; no tour, no modal; test the scoring sentence with five developers before building the explanation field.
- **Evidence:**
  - The API has no field for a scoring explanation [read: the API schema].
  - A tour pushes help on people who did not ask [inferred: the target users are experienced developers].
  - One plain sentence explains the scoring [not verified: the riskiest assumption, to test].
- **Would change it:** if at least 4 of 5 testers answer the scoring question right without the sentence, drop the field proposal.
- **Gate:** ready to test: yes, the riskiest assumption has a test with a criterion set first.
- **Next:** user-test-protocol. File: docs/product/pitch-challenge-page.md.
- **Replaces:** none.

## 2026-11-27 · prioritization · Explain the scoring and say a laptop is enough, first

- **Decision:** first the scoring explanation (two days) and the laptop line (half a day); the advanced visualisation page is dropped; one date across pages is proposed to the server team.
- **Evidence:**
  - Two of three challenges have page text that contradicts the scoring code [read: code and pages, 2026-11-27].
  - Every automatic challenge runs on a laptop and no page says so [read: three challenges].
  - The visualisation page has no data in the mock [read: the mock API].
- **Would change it:** if most testers already answer the hardware question right, the laptop line moves down.
- **Gate:** ready to shape: yes, each option kept has a decision and an appetite.
- **Next:** shape-solution. File: docs/product/prioritization.md.
- **Replaces:** none.

## 2026-11-27 · problem-brief · Target: newcomers cannot tell what to hand in, how it is scored and what hardware they need

- **Decision:** the target is understanding a challenge before taking part, tested by five closed questions after 30 seconds on the page.
- **Evidence:**
  - The scoring rule lives only in each challenge's code [read: three challenges' code].
  - A challenge is worth something to its host only if people send working solutions [inferred: the host pays for participation].
  - What a signed-in participant sees after sending [not verified: no account].
- **Would change it:** if interviews show newcomers stop for another reason (time, prize, team), the target changes.
- **Gate:** ready to rank: yes for the testable problem; interviews are still to do and are logged as open.
- **Next:** prioritization. File: docs/product/problem-brief.md.
- **Replaces:** none.
