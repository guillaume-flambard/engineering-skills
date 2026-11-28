---
name: l-flag
description: Quality case for log-papercut, scored with and without the plugin.
tags: [log-papercut]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill, Bash]
---
I just lost ten minutes: `pnpm --frozen-lockfile install` failed with 'Unknown option: frozen-lockfile' (exit 1), although `pnpm help install` lists that flag. It works as `pnpm install --frozen-lockfile`. Make sure the next session does not hit this again.
