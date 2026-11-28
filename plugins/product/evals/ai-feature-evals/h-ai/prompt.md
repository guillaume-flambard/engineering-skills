---
name: h-ai
description: Quality case for ai-feature-evals, scored with and without the plugin.
tags: [ai-feature-evals]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
We want to add an AI assistant that drafts replies to customer reviews for the hotels using our reputation-management tool (about 200 hotels, 30,000 reviews a month in 6 languages). The draft is shown to hotel staff, who edit and send it. How do we make sure the drafts are good enough before and after launch? Write the plan as a markdown document.
