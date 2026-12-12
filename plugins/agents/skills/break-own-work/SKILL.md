---
name: break-own-work
description: "Attack a finished change as a hostile tester before a person sees it: work from the requirements and the resulting code only, run a fixed list of attacks (silent failure, boundaries, doubles, concurrency, restart, timeouts, bad data, migration, forgotten paths), give every finding a reproduction, and report which attacks ran. Use when a feature is \"done\", before declaring a cross-module or risky change verified, or when asked to red-team, stress-test or try to break a change."
license: MIT
---

# Break your own work: find how it fails before someone else does

The author of a change tests what they meant to build. This skill takes the opposite seat: assume the change is wrong and find where. It works best in a separate agent or session that does not get the author's reasoning, only the requirements, the code and the running product.

## Inputs

- The requirements or acceptance criteria.
- The diff and the running product (app, API, CLI).
- Not the author's notes or commit messages, until the first attack pass is over: an explanation of why it works narrows what you look for.

## Steps

1. **Read the requirements, then the code.** List what the change promises and the inputs it accepts. Done when you can name every entry point the change touches.
2. **Run every attack on the list**, against each entry point:
   1. Silent failure: a wrong result with no error.
   2. Hidden assumptions: order, ownership, network, clock, locale.
   3. Boundaries: empty, zero, the maximum and one more, negative, duplicate, very long, emoji and other Unicode.
   4. Doubles: a double click, a double submit, the same job run twice.
   5. Concurrency: two writers, a read during a write, async steps interleaved.
   6. Restart: state restored, partly restored, or lost?
   7. Slow or broken network: a timeout, a 500, offline. Does the screen or the command hang or corrupt data?
   8. Bad data: wrong type, extra field, missing field, a huge payload.
   9. Old data: rows created before the change, read by the new code.
   10. Forgotten paths: the error path, cleanup, permissions, translations, accessibility labels.
   Done when every attack has a result for every entry point, or a reason it does not apply.
3. **Walk it cold, as its people**, when the change has a user interface. A fresh agent that reads no file of the project gets one goal per persona ("join and send a first entry") and the running product in a browser, and thinks aloud. It notes where it hesitates, where it loses something it typed, and how many screens each goal takes. Screen-by-screen reviews miss these journey defects: a page that opens scrolled to the middle, typed text lost without a warning, a task that takes four screens. Done when every persona's goal is reached or its blocker is written.
4. **Reproduce each finding**: steps, input, expected, actual, and the command or script whose output is the actual result. Every finding gets all five, a blocking one above all; a finding without a reproduction is a suspicion and is reported as one.
5. **Classify each finding**: product bug, test bug, flaky test, environment, outdated baseline, bad data. Only a product bug blocks the change. A timed test that fails when several agents load the machine is a flaky test: rerun it alone before counting it. Note whether the automated checks were green when the finding was made: a product bug found with every check green shows what the tests miss, and becomes a test.
6. **Hand over, do not fix.** Give the findings to whoever owns the change, with their reproductions. Each confirmed product bug becomes a regression test once fixed.
7. **Report**, even when nothing broke: which attacks ran, against what. "No findings" without the list is not evidence.

Template: [assets/template.md](assets/template.md).

## Writing the document

- Plain words; a reproduction someone else can follow without asking.
- Short: one line per attack that found nothing, a block per finding.
- Only what you ran: an attack you did not run is listed as not run. When you could only read the code, every result says so ("by reading"), and nothing is called working or rejected: a reading finds suspects, a run confirms them. With a shell, write and run a small script for the blocking findings. A result you did not see yourself (the tests pass, it runs on the given port) is attributed to whoever reported it: "the author reports the tests pass; they could not run here".

## Mistakes, and what to do instead

- Reading the author's explanation first. Attack from the requirements and the code.
- "Looks fine" after trying the happy path. Run the whole list.
- Findings with no reproduction. Reproduce, or label as a suspicion.
- Fixing the bug yourself in the same pass. Report it; the owner fixes and adds the test.
- Blocking on a flaky test or a broken environment. Classify it; only product bugs block.

## Ready for the next step when

- [ ] Every attack on the list has a result or a reason it does not apply, for every entry point.
- [ ] For a user interface, every persona was walked cold, with its goal reached or its blocker written.
- [ ] Every finding has a reproduction and a class.
- [ ] The report lists the attacks run, the findings and a verdict: survived, or blocked with the blocking reproductions.

## Worked example

A team-invitation feature reported done. Attacks on the accept link: a double click accepted twice and created two memberships (product bug, blocking: steps, request pair, expected one row, got two); a link opened while signed in as another account was accepted for that account (product bug, blocking); an expired link showed a blank page instead of a message (product bug, non-blocking). Restart, timeout and old-data attacks: nothing found. Verdict: blocked, with two reproductions.

## Next step

Once the blocking findings are fixed and covered by tests, hand the change to a person with `hand-off-to-human`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/break-own-work/](../../evals/break-own-work/).
