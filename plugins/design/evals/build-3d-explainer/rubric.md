# Rubric: build-3d-explainer

Criteria written before the runs from web standards (WCAG 2.2, Nielsen Norman Group) and front-end practice, not copied from the skill's text. Each one is a pass/fail grader in `x-package/graders/`.

## General

- G1 says what it knows from the request and what it assumes, and does not claim checks it did not run
- G2 is short and plain enough for one engineer to act on

### x-package

- X1 keeps all visible text in one data object and builds the sections from it
- X2 drives every movement from the scroll position, with one scene state per section
- X3 uses one visual metaphor built from simple geometry, with pinned library versions
- X4 handles reduced motion, a missing WebGL and keyboard navigation
- X5 says how each section should be checked at several widths, and does not claim visual checks it did not make
