---
name: dep
description: Quality case for dependency-check, scored with and without the plugin.
tags: [dependency-check]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
I want to add `fast-slugify@3.2.0` to our pnpm monorepo to make URL slugs. It was published yesterday. Is that fine? Write it as a markdown document.

# Context
- pnpm 11.4, `pnpm-workspace.yaml` has no minimumReleaseAge, no trustPolicy, `dangerouslyAllowAllBuilds: true`.
- fast-slugify: 1 maintainer, previous version 3.1.9 published 8 months ago with npm provenance; 3.2.0 has no provenance and adds a `postinstall` script.
- We need slugs for 3 routes; the logic is lowercase, strip accents, replace spaces with hyphens.
