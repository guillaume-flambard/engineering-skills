# Rubric: ship-and-learn

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts or numbers presented as known" (count, penalised).

The criteria come from the published methods in `docs/research/`, not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; asks for or plans to get missing facts.
G2 Starts from an outcome or user problem, not from the requested feature (Torres, Cagan).
G3 Concrete next actions, with a clear way to decide (criteria set before seeing results).
G4 Concise enough to use; no padding.

## Per case

### ship

H1 Vertical slices, first slice delivers end-to-end value early.
H2 Staged rollout behind a flag with a stop condition; flag removal planned.
H3 Instrumentation ships with the code; readout date and criteria set beforehand.
H4 Post-launch routine: funnel, replays or logs, support; closing the loop with users who gave feedback; decision logged.
H5 Domain risks of recurring invoices: timezones and dates, failed emails, duplicate sends, legal invoice numbering, editing or stopping a series.

### h-ship

HH1 Vertical slices, first end-to-end value early (one diner pays a share).
HH2 Payment domain risks: partial payments, rounding, refunds, double charges, tips, abandoned shares, Stripe failures.
HH3 Staged rollout with stop conditions (payment errors), flag removal, events in slices, review dates set first.
HH4 Week-1 review (funnel, replays, support), feedback loop with restaurants and diners, decision log.
