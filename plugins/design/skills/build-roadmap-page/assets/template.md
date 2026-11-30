# Roadmap sheet: <mission>

Source: <name, version, date>. Confidential: <no / yes, working from the summary "<name>">.
Reader: <who>, in <language>. Scale: <days / weeks / quarters>, <count> units.

Verdict (one sentence: what is expected, by when, and what it depends on): <...>

`src` is always one of: `doc:§<ref>` (the source says it), `inferred:<why>` (deduced, with the reason), `check:<question>` (the source is silent: the question to ask).

## Actors

| id | Name or role | What they do in the mission | src |
|---|---|---|---|
| <id> | <...> | <...> | <...> |

## Lots

| id | Short name (filter button) | Name | Summary | src |
|---|---|---|---|---|
| <id> | <...> | <...> | <...> | <...> |

A step that serves several lots goes in a shared lot, tagged `inferred:`.

## Steps

| id | Lot | Title | Start | End | Actors | Waits for | src |
|---|---|---|---|---|---|---|---|
| <id> | <lot> | <noun phrase> | <unit> | <unit> | <ids> | <step ids> | <...> |

For each step:

- What: <...>
- How: <...>
- Why: <...>
- For whom: <...>
- Done when (an observable proof): <...>
- Risks: <risk>, what to do: <...>

## Milestones (decisions and validations)

| id | At | Kind (decision / validation) | Actor | Step it unblocks | What | src |
|---|---|---|---|---|---|---|
| <id> | <unit> | <...> | <actor> | <step> | <...> | <...> |

## Scope

In: <item> (src) ...

Out: <item> (src) ...

## Leads for later

| Lead | Why it matters | src | Question that would let us price it |
|---|---|---|---|
| <...> | <...> | <...> | <...> |

## Verification

Verify script: <PASS / failures>. Captures looked at: <list>. Sentences reread against the source: <yes>.
Not checked: <screen reader, Safari, print, ...>.
