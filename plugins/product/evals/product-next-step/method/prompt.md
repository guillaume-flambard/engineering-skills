---
name: method
description: Quality case for product-next-step, scored with and without the plugin.
tags: [product-next-step]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
We run a small B2B helpdesk SaaS (about 40 paying teams). The founder wants to add AI-generated summaries of long support threads. I'm the only product engineer. Where do we start, and what should I do before writing code? The context is below.

# Context
- Product: helpdesk for small teams, web app, Postgres, PostHog already installed.
- 40 paying teams, about 300 agents (users). Threads average 9 messages; 12% exceed 25 messages.
- Founder's message: "Competitors all have AI summaries now, we need it this month."
- Support inbox (our own): 3 tickets in 6 months mention long threads ("hard to catch up after a weekend").
- No user interviews done on this topic.
