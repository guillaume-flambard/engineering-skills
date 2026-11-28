---
name: a-notes
description: Quality case for apply-liquid-glass, scored with and without the plugin.
tags: [apply-liquid-glass]
runs: 3
max_turns: 12
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
Review this SwiftUI notes app design before I build it: the sidebar, the note list cards, the note editor background and the toolbar all use `.glassEffect()`; the floating 'new note' button uses clear glass over a white editor; every container uses `cornerRadius(12)`. What should change?
