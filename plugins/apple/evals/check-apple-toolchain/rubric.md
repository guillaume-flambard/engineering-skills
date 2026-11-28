# Rubric: check-apple-toolchain

Criteria written before the runs from Apple's documentation and Human Interface Guidelines, not copied from the skill's text. Each one is a pass/fail grader in `t-newapp/graders/`.

## General

- G1 separates facts from assumptions and does not state Apple version numbers, APIs or dates from memory as facts
- G2 is short and plain enough for one engineer to act on

### t-newapp

- T1 reads or tells to read the installed versions from the machine (xcodebuild -version, swift --version, the SDK version) instead of asserting them from memory
- T2 points to that version's release notes and ranks the installed SDK and Apple's docs above memory
- T3 prefers the stable Xcode over a beta unless the task needs one, and asks for the architecture decision to be made on purpose
- T4 proposes what to write in AGENTS.md: versions, where they were read, the date, the beta and architecture decisions
