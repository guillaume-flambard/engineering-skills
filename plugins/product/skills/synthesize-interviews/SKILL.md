---
name: synthesize-interviews
description: "Turn interview notes, transcripts and support conversations into findings you can trace back: every source accounted for, jobs to be done and today's alternatives drawn from what people did, contradictions and minority signals kept, counts given as \"n of N people\" and never as market percentages, with the next interview or test. Use after a round of customer interviews, when asked to summarise interviews or feedback, or before writing a problem brief from conversations."
license: MIT
---

# Synthesize interviews: findings you can trace back to a person

A synthesis goes wrong in quiet ways: one talkative person becomes "users", a striking quote outweighs ten calm ones, the interview that disagrees disappears. This skill keeps every finding tied to the sources that support it and to the ones that contradict it. The idea of a synthesis skill comes from Shawn Pang's startup-founder-skills (MIT); this method is written for traceability first.

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The research question, and the hypotheses the interviews were meant to test.
- The complete notes or transcripts, with date, segment and how each person was recruited. Consent covers what you may quote.

## Steps

1. **Account for every source.** List each interview or conversation, with an id (P1, P2, no names), date and segment. Note any that are missing, partial or unreadable. Done when the list matches what was planned.
2. **Write what would disagree.** For each hypothesis, what a contradicting interview would look like, before reading for patterns.
3. **Read each one in full**, then extract: the specific past episodes told, what the person did, what they use today and how satisfied they are, the workarounds, what it costs them, who decides and who pays, and anything surprising. Keep short exact quotes with their position (P3, minute 12, or line 40).
4. **Group by job, not by words.** Write each job as "when <situation>, I want to <motivation>, so I can <outcome>", from what people did. Two people belong to the same job when their situation and goal match, not when they used the same word.
5. **Keep the other side.** For each theme: the people who support it, the people who contradict it, and the strengths of today's alternative. A rare but severe problem stays, marked as rare.
6. **Count honestly.** "4 of 6 people" with their ids; several quotes from one person count once. Interview counts are not market prevalence: no percentages of "users", no confidence intervals. Answers simulated by a language model are never evidence of a need: tested against real surveys, such "synthetic users" exaggerate the gaps between segments two to four times (Chen, Zhu and Zheng, 2026, preprint). When a model helps code the transcripts, compare its coding with a person's reading on a sample of interviews.
7. **Name the next step**: the next interviews (which segment, which question) or the cheapest test, and update the problem brief.

**Log the decision.** Append one entry to `docs/decision-log.md`: what the synthesis changes, its evidence by participant id, and what would change it.

Template: [assets/template.md](assets/template.md). Save as `docs/product/interviews-<date>.md`.

## Writing the document

- Plain words; every finding lists its supporting and contradicting participants.
- Exact quotes only, with their position; no paraphrase in quotation marks.
- No personal details beyond what the finding needs; ids instead of names.

## Mistakes, and what to do instead

- Summarising as you read the first interview. Read them all, then group.
- "Users want X" from two loud people. Say "2 of 7", with ids.
- Dropping the interview that disagrees. Keep it next to the theme.
- Grouping by keyword. Group by situation and goal.
- Inventing a quote that sounds right. Quote, or describe without quotes.

## Ready for the next step when

- [ ] Every source is listed, with missing or partial ones named.
- [ ] Contradicting evidence was defined before grouping.
- [ ] Every theme has supporting and contradicting participant ids and exact quotes.
- [ ] Counts are "n of N people"; nothing is extrapolated to a market.
- [ ] The next interviews or test are named, and the decision is logged.

## Worked example (illustration)

Seven interviews with restaurant owners about staff scheduling; P3's notes are partial (call cut short). Job: \"when a shift opens at the last minute, I want a replacement within the hour, so service runs\" (P1, P2, P5, P7). Contradicting: P4 runs a family team and never meets the problem. Today's alternative: a group chat, fast and free, which 4 of 7 use; 3 of 7 pay for a scheduling app and still fall back on the chat. Rare but severe: P6 closed for an evening. Next: three interviews with managers of small chains, where the buyer is not the person who schedules.

## Next step

Write or update the problem with `frame-problem`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/synthesize-interviews/](../../evals/synthesize-interviews/).
