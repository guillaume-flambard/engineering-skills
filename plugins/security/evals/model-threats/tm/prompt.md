---
name: tm
description: Quality case for model-threats, scored with and without the plugin.
tags: [model-threats]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Threat model our new feature before we build it: participants upload a Python file, we run it against a hidden test set and show them a score on a leaderboard. Write it as a markdown document.

# Context
- Web front end in React; API in Rust; a worker pulls submissions from a queue and runs them.
- Plan for the worker: `docker run python:3.13 python submission.py` with the test set mounted read-only at /data.
- The worker VM also holds the queue credentials in its environment.
- Results: the worker returns stdout, stderr and the score; the front end shows all three.
- Limit: none yet on submissions per day.
