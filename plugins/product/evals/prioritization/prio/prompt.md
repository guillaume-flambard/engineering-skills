---
name: prio
description: Quality case for prioritization, scored with and without the plugin.
tags: [prioritization]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Here is our backlog for a newsletter tool (below). We have no reliable traffic numbers per feature. In what order should we build these, and why? Write it as a markdown document.

# Context: Letterly (newsletter tool for indie writers, 2,300 writers, 18% paying)
Goal for the quarter: more free writers become paying.
Backlog:
1. Custom domains (paid feature). 14 support requests in 3 months, 3 churned users cited it.
2. Dark mode for the editor. 22 upvotes on the public board.
3. Paid subscriptions via Stripe for writers' readers. Founder's pet project; big build (Stripe Connect).
4. Better import from Substack. Sales says 5 prospects stalled on import; import errors are 9% of imports (logs).
5. AI subject-line suggestions. Competitor launched it last month.
6. Fix: scheduled sends sometimes go out 10 minutes late. 6 tickets.
