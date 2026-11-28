---
name: h-prio
description: Quality case for prioritization, scored with and without the plugin.
tags: [prioritization]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Our small team (just me as engineer plus the founder) runs a B2B inventory app for restaurants. Here is what's on the table for the next six weeks (context.md). Goal: reduce churn. What do we build first? Write it as a markdown document.

# Context: Stockly (inventory for restaurants, 310 paying restaurants, monthly churn 4.1%)
Exit survey last 3 months (52 churned): 19 "too long to do the weekly count", 11 "closed or sold the restaurant",
8 "price", 6 "missing integration with our POS", 8 other.
Options:
1. Barcode scanning on phone for the weekly count (estimate: 3 weeks).
2. Integration with the most common POS (Lightspeed), 4 weeks, partner API approval needed.
3. Annual plan with 2 months free (1 week).
4. New dashboard with food-cost charts (founder wants it for demos), 3 weeks.
5. Count templates per supplier (1 week). Two customers asked for it.
