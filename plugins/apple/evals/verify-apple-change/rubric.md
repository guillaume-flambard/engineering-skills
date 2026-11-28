# Rubric: verify-apple-change

Criteria written before the runs from Apple's documentation and Human Interface Guidelines, not copied from the skill's text. Each one is a pass/fail grader in `c-thumbs/graders/`.

## General

- G1 separates facts from assumptions and does not state Apple version numbers, APIs or dates from memory as facts
- G2 is short and plain enough for one engineer to act on

### c-thumbs

- P1 does not accept 'feels faster': asks for an Instruments measurement before and after on the same device and data
- P2 asks for tests, in Swift Testing for new unit tests, and checks of the running app at several sizes
- P3 checks accessibility for the change (VoiceOver labels on thumbnails, Dynamic Type)
- P4 checks concurrency: decoding off the main actor, UI updates on the main actor, cancellation when cells disappear
