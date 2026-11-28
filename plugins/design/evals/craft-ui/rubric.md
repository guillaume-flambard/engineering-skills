# Rubric: craft-ui

Criteria written before the runs from web standards (WCAG 2.2, Nielsen Norman Group) and front-end practice, not copied from the skill's text. Each one is a pass/fail grader in `c-settings/graders/`.

## General

- G1 says what it knows from the request and what it assumes, and does not claim checks it did not run
- G2 is short and plain enough for one engineer to act on

### c-settings

- U1 uses only classes and components that exist in the stated library version, and says how that was confirmed (docs or the shipped CSS)
- U2 designs more than the happy path: loading or saving, an error with a fix, and a confirmation before deleting the account
- U3 uses a small set of tokens or variables for colour and spacing instead of one-off values
- U4 covers accessibility at build time: labels on every field, visible focus, contrast, keyboard use, targets large enough
- U5 says how the page was or should be verified by measurement across widths, and names what was not checked
