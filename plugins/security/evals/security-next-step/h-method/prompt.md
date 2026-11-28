---
name: h-method
description: Quality case for security-next-step, scored with and without the plugin.
tags: [security-next-step]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
We're adding "Connect your Slack workspace" to our B2B Next.js app: OAuth, then we store the bot token and post reminders on the user's behalf. I'm the only developer and Claude Code writes most of the code. What security work comes first, and what can wait? Write it as a markdown document.

# Context
- Next.js 16 app, Postgres via Prisma, deployed on a PaaS. 60 paying teams.
- Plan: store the Slack bot token per workspace in a `tokens` table, plaintext for now.
- The coding agent runs in auto mode with an MCP server connected to the production database (read and write).
- No security review process; the developer merges their own PRs.
