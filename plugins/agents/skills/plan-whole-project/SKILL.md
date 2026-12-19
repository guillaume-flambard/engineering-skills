---
name: plan-whole-project
description: "Plan, build and close a substantial change with a coding agent without false \"done\" claims: classify the risk first (trivial, bounded, cross-module, high-risk), scale the process to it, model the whole change before coding, give every requirement an acceptance criterion and evidence, and stop at \"ready for manual acceptance\" with a checklist for the person. Use before and during any non-trivial change, a feature spanning several modules, a migration, auth or data work, or when asked \"is it done?\"."
license: MIT
---

# Plan the whole project: model the change, prove it, close it honestly

An agent's most common failure is not bad code: it is a "done" that is not done. The happy path works, its own tests pass, and the error paths, the migration or the old behaviour were never checked. This skill models the whole change before coding and closes only on evidence. The process grows with the risk, never with the size of the repository.

## Inputs

- The request, and the ticket or spec it belongs to.
- The project's `AGENTS.md`, the code and tests the change touches, and any existing glossary, architecture notes or decision log. Reuse them; do not rewrite them.

## Steps

1. **Classify the risk**, from what the change touches, before writing anything:

   | Tier | Examples | Minimum process |
   |---|---|---|
   | T0 trivial | a typo, a comment, formatting | edit, read the diff, run the relevant check |
   | T1 bounded | an isolated feature, a small UI state, no security or persistence impact | one to three acceptance statements, a failing test first when behaviour changes, minimal code, the focused test, the diff |
   | T2 cross-module | new domain behaviour, a coordinated API and UI change, a moderate refactor | a short delta spec (scope, invariants, acceptance, interfaces, failure modes), red-green-refactor, the adjacent integration tests, the CI and the automated PR review where one runs |
   | T3 high-risk | auth, permissions, secrets, personal data, migrations, destructive changes, backups, a production deploy that can lose data or lock users out, a public contract | every step below, with independent verification |

   Escalate the moment a change turns out to touch a T3 boundary. Done when the tier and its reason are written.
2. **Model the whole change** (T2 and T3). Write, in one short file or reusing an existing one: the intent (goal, non-goals, the user-visible outcome, the sentence that will be true when it is finished); the system map (what the change touches, what it must not break); the spec for what applies (behaviour, flows, data, errors, edge cases, recovery, concurrency, compatibility, security, privacy, performance, accessibility, observability, deployment). Mark a category "not applicable" with a reason; never skip one silently. No code before this is written.
3. **Acceptance criteria.** Give every requirement an ID and a criterion that a test or a person can check. Done when no requirement lacks one.
4. **Work graph.** Break the work into small items, each with its priority (P0 blocks the outcome, P1 must ship, P2 and P3 can wait), its dependencies, and the criterion it proves. Work discovered on the way goes into the graph with a priority; work outside the request is listed, not done.
5. **Build in small steps.** One writer per file. The first useful test or visible diff comes early. Add an abstraction only when two real responsibilities need it.
6. **Verify, independently.** Run the checks the tier requires. For T3, a second pass by someone or something that did not write the code tries to break it; for T2 the CI and the automated PR review are enough (see `break-own-work`). A check that could not run is "blocked", never "passed".
7. **Keep the evidence.** For each acceptance criterion, the command or observation that proves it, with its result.
8. **Close honestly.** While any P0 or P1 item, failing criterion, or critical or high risk remains, say "in progress" and list the blockers; never "done", "finished" or "ready". When everything the agent controls passes, report **ready for manual acceptance**, with the shortest checklist that lets the person see the result themselves. "Done" comes after their acceptance. Count, in the report, the "done" or "ready" claims made during the work and how many a later check contradicted (the full check on the main branch, a cold review, the person's refusal), with both numbers: it is how a false "done" becomes visible.
9. **Close the tracker loop.** Close the tickets the work resolved, with the evidence; split out any part that waits on a person or another team as its own ticket.

Template: [assets/template.md](assets/template.md). Keep it in the project, for example `docs/plans/<change>.md`, and reuse existing docs instead of copying them.

## Writing the document

- Plain words; say what each tier or priority means the first time it appears.
- Short: T1 fits in a few lines; only T3 gets the full set of sections.
- Every "verified" points to a command, a test name or an observation someone else can repeat.

## Mistakes, and what to do instead

- Several agents in parallel, each green on its own branch. Rerun the full check on the main branch, from a clean cache, before each push: what passes on a branch can fail once merged.
- Numbered scenarios or ids handed out by each agent. Reserve a range per agent, or they collide.
- Coding from the request alone. Model the change first, even in five lines.
- The full ceremony for a typo. Classify first; the tier sets the process.
- "Tests pass" as proof of done. Tests written by the implementer prove the happy path at best; check the acceptance criteria and the error paths.
- A check marked passed because the tool was missing. Mark it blocked and say what is missing.
- Fixing everything noticed on the way. Log it with a priority; do what the request needs.
- Declaring "done" for something a person must still try. Stop at ready for manual acceptance.

## Ready for the next step when

- [ ] The tier and its reason are written.
- [ ] For T2 and T3, the model exists and every category is filled or marked not applicable with a reason.
- [ ] Every requirement has an acceptance criterion, and every criterion has evidence.
- [ ] No P0 or P1 item, failing criterion, or critical or high risk remains.
- [ ] The report says ready for manual acceptance, with a checklist, or lists the blockers.

## Worked example

A T2 change in a web app: add team invitations. Model: invite by email, accept by link, expiry after 7 days, an invite to an existing member is refused, the invitee's email never reaches analytics. Seven acceptance criteria, each with a test name. Work graph: P0 the invite and accept flow, P1 expiry and duplicate refusal, P2 resending. Independent pass: a reviewer agent tried a reused link and a link opened by another account, and found the second one accepted. Fixed, test added. Report: ready for manual acceptance, with a four-step checklist (invite a colleague, open the link in another browser, accept, see the team).

## Next step

Hand the result to a person with `hand-off-to-human`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/plan-whole-project/](../../evals/plan-whole-project/).
