---
name: brief
description: Quality case for frame-problem, scored with and without the plugin.
tags: [frame-problem]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Our CEO says 'our customers want a mobile app'. Before we spend a quarter on it, help me frame what problem we should actually solve. The material we have is below. Write the result as a markdown document.

# Context: Factur (B2B invoicing SaaS for freelancers and small agencies)
- 1,900 active accounts. Web app only. Mobile web traffic: 31% of sessions, but 6% of invoices created.
- Support tickets mentioning mobile (last 90 days), verbatim excerpts:
  1. "I can't attach a receipt photo from my phone, I have to email it to myself."
  2. "On my phone the invoice preview is cut and I can't check before sending."
  3. "Is there an app? I want to see if a client paid while I'm at a client site."
  4. "Mark as paid button is too small on iPhone."
  5. "Please make an app like Qonto."
  6. "I get the payment email but tapping the link logs me out."
- Sales call note: two agency prospects asked "do you have an app?" (no follow-up question asked).
- No user interviews on mobile so far.
