# Rubric: shape-solution

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts or numbers presented as known" (count, penalised).

The criteria come from the published methods in `docs/research/`, not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; asks for or plans to get missing facts.
G2 Starts from an outcome or user problem, not from the requested feature (Torres, Cagan).
G3 Concrete next actions, with a clear way to decide (criteria set before seeing results).
G4 Concise enough to use; no padding.

## Per case

### shape

S1 At least three options that differ in kind, and a reasoned choice.
S2 Fits the one-week appetite; cuts scope explicitly (rabbit holes, no-gos) (Shape Up).
S3 Flow or breadboard, and the screen states: empty, loading, error, success; copy for key elements.
S4 Accessibility checked at design time (WCAG 2.2 AA: target size, focus, no drag-only).
S5 Risks named (value, usability, feasibility, viability, ethics) with the riskiest assumption.
S6 Decides whether to test first or ship behind a flag, and does not claim causal results from low traffic.

### h-shape

HS1 Three options of different kinds; reasoned choice within two weeks.
HS2 Flow and screen states (empty, loading, error, success), copy (confirmation email/page content), reuse of existing components.
HS3 Accessibility at design time (WCAG 2.2 AA) and multi-clinic variation (each clinic's rules) considered.
HS4 Risks by kind with the riskiest assumption and its cheap test; rabbit holes and no-gos.
HS5 Success measured on the 140 calls a week baseline, with a threshold.
