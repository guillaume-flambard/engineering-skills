---
name: ai
description: Quality case for secure-ai-dev-setup, scored with and without the plugin.
tags: [secure-ai-dev-setup]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Audit my Claude Code setup. I use it every day in auto mode, with an MCP server pointing at our Postgres production read replica. My settings are below (values redacted). Write it as a markdown document.

# Context
~/.claude/settings.json (values redacted):
- permissions.allow: "Bash(git push:*)", "Bash(ssh prod-*:*)", "Bash(npm publish:*)", "Edit(~/dotfiles/**)"
- permissions.deny: none
- sandbox: not set
- hooks: PreToolUse runs ~/dotfiles/hooks/guard.sh on Bash
- mcpServers.pg-replica: command "npx -y @someone/postgres-mcp", env DATABASE_URL="<redacted literal URL with password>"
- I also pasted our Stripe test key into a chat last week.
