---
name: h-method
description: Quality case for product-next-step, scored with and without the plugin.
tags: [product-next-step]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
We make a booking tool for yoga studios (120 studios, about 9,000 end customers book through us each month). A big studio chain says it will sign if we add a waitlist for full classes. I'm the only product engineer. How should I approach this before coding? Context below.

- 120 studios, 31 on the paid plan. The chain has 14 studios.
- Classes are full 22% of the time (database, last 60 days).
- Support: 9 tickets in 6 months asking for a waitlist; 4 from the same studio.
- Competitor A has a waitlist; Competitor B does not.
