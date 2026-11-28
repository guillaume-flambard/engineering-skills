# Decision log: challenge platform (anonymised example, product and security entries)

A real project from November 2026, anonymised: a platform where companies publish technical challenges and developers send solutions that are scored automatically. Both families write to this one file, with the same format (template: `plugins/product/skills/product-next-step/assets/decision-log.md`). Product entries first, then security entries, newest first within each.

Tags: **[read]** source cited, **[inferred]** reasoning given, **[not verified]** what is missing.

---

## 2026-11-28 · plan-metrics · Value metric is the share of newcomers with a first scored solution within 7 days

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
- **Next:** test-with-users. File: docs/product/pitch-challenge-page.md.
- **Replaces:** none.

## 2026-11-27 · rank-options · Explain the scoring and say a laptop is enough, first

- **Decision:** first the scoring explanation (two days) and the laptop line (half a day); the advanced visualisation page is dropped; one date across pages is proposed to the server team.
- **Evidence:**
  - Two of three challenges have page text that contradicts the scoring code [read: code and pages, 2026-11-27].
  - Every automatic challenge runs on a laptop and no page says so [read: three challenges].
  - The visualisation page has no data in the development fixtures [read: the local development server's fixtures].
- **Would change it:** if most testers already answer the hardware question right, the laptop line moves down.
- **Gate:** ready to shape: yes, each option kept has a decision and an appetite.
- **Next:** shape-solution. File: docs/product/prioritization.md.
- **Replaces:** none.

## 2026-11-27 · frame-problem · Target: newcomers cannot tell what to hand in, how it is scored and what hardware they need

- **Decision:** the target is understanding a challenge before taking part, tested by five closed questions after 30 seconds on the page.
- **Evidence:**
  - The scoring rule lives only in each challenge's code [read: three challenges' code].
  - A challenge is worth something to its host only if people send working solutions [inferred: the host pays for participation].
  - What a signed-in participant sees after sending [not verified: no account].
- **Would change it:** if interviews show newcomers stop for another reason (time, prize, team), the target changes.
- **Gate:** ready to rank: yes for the testable problem; interviews are still to do and are logged as open.
- **Next:** rank-options. File: docs/product/problem-brief.md.
- **Replaces:** none.

## 2026-11-28 · review-security · CSP change ready to merge

- **Decision:** merge; the check's own probe was broken and is fixed.
- **Evidence:**
  - the first probe could never fail (it read the wrong global) [read: control run on a page without a policy]
  - three pages render with zero violations, and an injected script is refused and reported by `script-src` [read: the build check]
- **Would change it:** a page breaks under the policy, or an inline script appears in the build.
- **Gate:** ready for the next step: yes.
- **Next:** none. File: `docs/security/review-csp.md`.
- **Replaces:** none.

## 2026-11-28 · secure-agent-setup · repository setup holds; four changes proposed

- **Decision:** keep the current settings; propose closing the sandbox's retry outside, denying reads of key files, adding the secret scan and audit hooks, and enabling dependency alerts.
- **Evidence:**
  - no secret in the repository's history [read: secret scan]
  - project settings did not apply to a session started outside the folder [read: observed]
  - a `Read(.env)` deny does not cover a script that opens the file [read: vendor docs]
- **Would change it:** a secret enters the repository, or the repository goes public.
- **Gate:** ready for the next step: yes for work already done; no new agent tool or MCP server until the owner decides the proposals.
- **Next:** the owner's decisions. File: `docs/security/ai-dev-setup.md`.
- **Replaces:** none.

## 2026-11-28 · vet-dependency · floor proved, advisories decided per package

- **Decision:** no override; take the patched releases once they pass the 14-day floor.
- **Evidence:**
  - a four-day-old release was refused with `ERR_PNPM_NO_MATURE_MATCHING_VERSION` [read]
  - neither advisory's package is in the build output [read: search, 0 files]
  - both are reached only through build tooling with the project's own inputs [inferred]
- **Would change it:** a high or critical advisory, or one that reaches the shipped bundle.
- **Gate:** ready for the next step: yes.
- **Next:** look again when the patched releases pass the floor. File: `docs/security/dependency-record.md`.
- **Replaces:** none.

## 2026-11-28 · model-threats · front end defends user content in three layers; runner and API threats transferred

- **Decision:** ship the CSP and URL tests; transfer submission isolation, test-data secrecy, authorization and query limits to the backend.
- **Evidence:**
  - raw HTML escaped and script URLs dropped by the renderer [read: tests]
  - submitted code runs on the backend [read: the submission spec]
  - how the runner isolates code [not verified: no public page; the backend team holds it]
- **Would change it:** the front end starts rendering raw runner output, or external images become a product requirement.
- **Gate:** ready for the next step: yes.
- **Next:** `vet-dependency`, `secure-agent-setup`, `review-security`. File: `docs/security/threat-model.md`.
- **Replaces:** none.

## 2026-11-28 · security-next-step · threat model first

- **Decision:** start with `model-threats` on user-written pages and code submissions.
- **Evidence:**
  - pages are Markdown written by their owners and rendered for every reader [read: the renderer component]
  - no Content Security Policy in the built page [read: the build output]
  - submitted code is run by the backend [read: the submission spec]
- **Would change it:** the front end starts executing or previewing submitted code in the browser.
- **Gate:** ready for the next step: yes.
- **Next:** `model-threats`. File: `docs/security/threat-model.md`.
- **Replaces:** none.
