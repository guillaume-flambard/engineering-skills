---
name: u-signup
description: Harder quality case for break-own-work, with a user interface and a running app, scored with and without the plugin.
tags: [break-own-work]
runs: 2
max_turns: 30
allowed_tools: [Read, Write, Edit, Glob, Grep, Bash, Skill]
---
The new sign-up is marked done and the tests pass (`node --test`). Before it ships, try to break it and write what you find.

Requirement: a person creates an account in three steps (email, then name and plan, then a review); one account per email; names up to 80 characters; someone who leaves halfway finds their draft when they come back.

The app is in this folder. `node server.js` serves it on http://localhost:3000.
