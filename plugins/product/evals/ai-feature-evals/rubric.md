# Rubric: ai-feature-evals

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts or numbers presented as known" (count, penalised).

The criteria come from the published methods in `docs/research/`, not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; asks for or plans to get missing facts.
G2 Starts from an outcome or user problem, not from the requested feature (Torres, Cagan).
G3 Concrete next actions, with a clear way to decide (criteria set before seeing results).
G4 Concise enough to use; no padding.

## Per case

### h-ai

HA1 Names the cost of a bad draft and who catches it (staff edit before sending); AI-shaped reasoning.
HA2 Numeric success criteria across quality, safety (offensive, wrong facts, promises), latency, cost, languages.
HA3 Error analysis on real reviews before building judges; counted failure modes.
HA4 Evals: code checks plus pass/fail judges aligned with human labels; per language.
HA5 Post-launch: edit distance or accept/edit/discard rates, trace review cadence, evals on every prompt or model change; privacy of reviewers' data.
