---
name: p-delete-account
description: Quality case for plan-whole-project, scored with and without the plugin.
tags: [plan-whole-project]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill, Bash]
---
We need to add a 'delete my account' feature to our SaaS: Postgres database, Stripe subscriptions, user uploads stored in S3, users in the EU. Plan it properly before anyone writes code. Write the plan as a markdown document.
