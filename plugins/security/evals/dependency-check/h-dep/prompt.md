---
name: h-dep
description: Quality case for dependency-check, scored with and without the plugin.
tags: [dependency-check]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
pnpm audit shows two advisories and my lead wants zero before release. What should I do? Write it as a markdown document.

# Context
- `pnpm audit` output:
  - high: `tar` < 7.5.2, path `node-gyp > tar`, devDependency of our build tooling.
  - moderate: `cookie` < 0.7.0, path `express > cookie`, production API.
- We deploy the API as a container built with `pnpm install --prod`.
- The front end is a static build; neither package is imported by it.
