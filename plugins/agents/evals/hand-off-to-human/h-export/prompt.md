---
name: h-export
description: Quality case for hand-off-to-human, scored with and without the plugin.
tags: [hand-off-to-human]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
You just finished this change in our app, and a colleague has to approve it. Write what they need so they don't have to read our session.

What happened in the session: added a CSV export button on the orders table; new endpoint GET /api/orders/export that streams rows with the current filters; files changed: OrdersTable.tsx, api/orders/export.ts, api/orders/export.test.ts, package.json (added the csv-stringify dependency). Ran `pnpm test export` (12 passed) and exported 50,000 rows locally in 3.1 s. Did not try opening the file in Excel. We chose streaming instead of a background job because there is no job queue yet. The export ignores the column the user hid in the table.
