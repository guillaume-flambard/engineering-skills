---
name: v-exports
description: Quality case for verify-evidence, scored with and without the plugin.
tags: [verify-evidence]
runs: 3
max_turns: 12
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Our PM says 'everyone complains that CSV exports time out'. Before we spend a sprint on it, check how solid that is. Here is what I collected:
- Forum thread A (2026-10-02): user 'mk' says exports time out over 50k rows; 14 replies '+1'.
- Forum thread B (2026-10-03): same text by user 'mk_dev', 3 replies.
- Review site (2026-09-20, user 'Lena, ops lead'): 'export of large reports hangs'.
- GitHub issue #812 (2026-10-10, user 'pjames'): 'export endpoint returns 504 at about 60k rows', with a trace.
- Our changelog (2026-10-15): 'Exports now stream; fixes timeouts on large reports.'
- Tweet (2026-10-20) quoting thread A.
