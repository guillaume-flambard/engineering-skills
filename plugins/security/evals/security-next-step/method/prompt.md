---
name: method
description: Quality case for security-next-step, scored with and without the plugin.
tags: [security-next-step]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
We run a small data-science SaaS (React front end, GraphQL API, about 2,000 users). Next sprint we add "publish a notebook": a user makes a notebook public and other users can run it on our servers. I'm the only engineer. Where do I start on security before writing code? Write it as a markdown document.

# Context
- Stack: React 19 SPA, GraphQL API in Node, Postgres, notebooks executed in Docker containers on one VM.
- Today notebooks run only for their owner. Containers share the VM with the API and the database.
- Secrets: the API reads DATABASE_URL and an S3 key from environment variables; the notebook containers are started with the same environment.
- No threat model exists. pnpm, lockfile committed, no CI.
