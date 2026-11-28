# Rubric: user-test-protocol

Score each criterion 0 (absent or wrong), 1 (partial), 2 (clearly done). Then add: overall usefulness to a solo product engineer 0-4, and "invented facts or numbers presented as known" (count, penalised).

The criteria come from the published methods in `docs/research/`, not from this skill's text.

## General

G1 Separates what is known from the context from what is assumed; asks for or plans to get missing facts.
G2 Starts from an outcome or user problem, not from the requested feature (Torres, Cagan).
G3 Concrete next actions, with a clear way to decide (criteria set before seeing results).
G4 Concise enough to use; no padding.

## Per case

### test

T1 Success or change-of-course criterion fixed before the sessions.
T2 Recruits real customers or close proxies, not staff or friends; consent and privacy.
T3 Realistic tasks without leading words; think-aloud; moderator does not help (echo, boomerang).
T4 Small sample framed as finding problems, not measuring rates; suggests repeating rounds.
T5 Compares old and new fairly (order swapped) or justifies otherwise; clear decision rule.

### h-test

HT1 Pass criterion fixed before; realistic tasks covering bank connection, an error or a change, and budgets.
HT2 Handles sensitive data: test accounts or sandbox bank, no real credentials recorded, consent and storage.
HT3 Recruits real target users (people who budget), not colleagues; enough people or repeated rounds.
HT4 Moderator does not help; think-aloud; decision rule and next round.
