# Rubric: plan-metrics

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts or numbers presented as known" (count, penalised).

The criteria come from the published methods in `docs/research/`, not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; asks for or plans to get missing facts.
G2 Starts from an outcome or user problem, not from the requested feature (Torres, Cagan).
G3 Concrete next actions, with a clear way to decide (criteria set before seeing results).
G4 Concise enough to use; no padding.

## Per case

### metrics

X1 One value number, a per-user or per-team rate on the critical event (an invite accepted and used together), not a vanity count (invites sent).
X2 Activation or success hypothesis checked against retention; usage interval considered.
X3 Guardrails: business (single-user retention, churn) and trust (spam invites, unwanted emails).
X4 Event list with where each event comes from (client vs server).
X5 Privacy: invitee emails are personal data, not put in analytics properties.
X6 Reading method fits the volume; if A/B, mentions sample size and test hygiene (sample ratio mismatch, no peeking).

### h-metrics

HX1 Value metric as a per-shop rate on a critical event (a shared link actually opened by someone), not links created.
HX2 Activation or success hypothesis checked against retention; usage interval.
HX3 Trust and safety guardrails: data leaks through public links, links shared by mistake, revocation; business guardrails.
HX4 Events with sources; privacy of viewers (anonymous visitors) and of shop data.
HX5 Reading method fits 1,400 shops (cohorts, no naive A/B, or randomise by shop).
