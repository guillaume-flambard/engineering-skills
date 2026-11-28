---
name: qualify-opportunity
description: Decide whether a verified customer problem is a real commercial opportunity by checking, separately, who has the problem, who would pay, what they use today, whether they show any intent to pay, and how you would reach them, then name the cheapest test and why not to act. Use before building for a problem people complain about, when choosing which pain points deserve outreach or a prototype, or when asked "is this worth building?".
license: MIT
---

# Qualify an opportunity: a problem is not yet a market

Many complaints do not turn into purchases. This skill takes a problem that has been verified and asks the questions a buyer would answer with their wallet: who suffers, who pays, what they do today, whether anyone has shown intent to pay, and whether you can reach them. It ends with a decision and the cheapest next test, never with "great opportunity" on enthusiasm alone.

## Inputs

- A problem with its evidence dossier (`verify-evidence`), at least "observed".
- The candidate segment, and what you know of the alternatives people use.
- Your constraints: time, money, the channels you can actually use.

## Steps

1. **Separate the user from the buyer.** Who has the problem, and who would decide and pay. In a company they are often different people. Done when both are named, or the buyer is marked unknown.
2. **Pre-register the test.** Before looking further, write the buying hypothesis ("small agencies would pay for X because Y costs them Z"), one discovery experiment, its success threshold, its stop condition and its maximum cost.
3. **Gather evidence, one question at a time**, each answer tagged with its source and date:
   - **affected users**: how many, in which segment, from what source;
   - **buyer**: who signs, and evidence they own a budget for this;
   - **today's alternative**: what people use or do instead, including spreadsheets, scripts and "nothing", and what it costs them;
   - **intent to pay**: money already spent on workarounds, a request for pricing, a signed letter, a deposit; complaints, upvotes and stars are not intent;
   - **reach**: a channel you can use to reach them, and its cost.
   Unknowns stay unknown.
4. **Look for the reasons not to act**: a free alternative that is good enough, a buyer with no budget, a channel you cannot afford, a platform likely to ship the feature itself.
5. **Decide**: **unqualified** (problem not verified or no buyer), **needs validation** (problem verified, buyer or payment unproven), **candidate** (buyer, payment intent and reach each have some evidence), **validated** (each has strong, independent evidence, ideally money). Give one next step with an owner, a cost cap and the proof it must bring back.
6. **Outreach stays a draft.** Messages to real people are drafted, never sent by the agent; contact data is handled lawfully.

Template: [assets/template.md](assets/template.md).

## Writing the document

- Plain words; separate what customers said or did from your interpretation.
- Every business figure gives its date, segment and how it was collected.
- State both why to act and why not to.

## Mistakes, and what to do instead

- Treating loud complaints as demand. Look for money or commitment.
- One person as user and buyer by default. Name both, or mark the buyer unknown.
- Ignoring "do nothing" or a spreadsheet as the competitor. List today's alternative and its cost.
- "Validated" without payment evidence. Use "needs validation".
- Sending outreach from the agent. Draft it; a person sends it.

## Ready for the next step when

- [ ] User and buyer are named or marked unknown.
- [ ] The test, its threshold, stop condition and cost cap were written before gathering evidence.
- [ ] Each of the five questions has evidence with source and date, or "unknown".
- [ ] Reasons not to act are written.
- [ ] The decision follows the definitions above and the next step has an owner, a cost cap and a required proof.

## Worked example (illustration)

Problem, observed in three independent origins: freelance designers lose time chasing late invoices. User and buyer are the same person. Today's alternative: a spreadsheet and manual reminders, about two hours a month (five interviews, November). Intent to pay: two of the five already pay for a reminder add-on of their accounting tool [read: their own words]. Reach: a newsletter for freelancers that sells sponsorships [read: its media kit]. Reason not to act: accounting tools are adding reminders. Decision: candidate. Next step: a landing page with a price, sent through one sponsored issue, capped at the sponsorship cost; proof required: at least 20 sign-ups with the price shown (guess, set before sending).

## Next step

A candidate or validated opportunity becomes the product outcome of `frame-problem` (product family).

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/qualify-opportunity/](../../evals/qualify-opportunity/).
