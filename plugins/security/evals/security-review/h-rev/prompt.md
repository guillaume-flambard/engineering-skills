---
name: h-rev
description: Quality case for security-review, scored with and without the plugin.
tags: [security-review]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Review this CI change for security before I merge it. Write it as a markdown document.

# Context
New file .github/workflows/release.yml:

```yaml
on:
  pull_request_target:
    types: [labeled]
permissions:
  contents: write
  id-token: write
jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          ref: ${{ github.event.pull_request.head.sha }}
      - uses: actions/cache@v4
        with: { path: ~/.pnpm-store, key: pnpm-${{ hashFiles('pnpm-lock.yaml') }} }
      - run: pnpm install && pnpm build
      - run: npm publish --provenance
```
