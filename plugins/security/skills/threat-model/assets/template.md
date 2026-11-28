# Threat model: <feature>

Date: <YYYY-MM-DD> · Author: <name> · Stack read from: <lockfile, versions> · Tags: **[read]**, **[inferred]**, **[not verified]**

## 1. What we are building

<One paragraph: who uses it, what data it reads and writes.>

| Actor | Can do |
|---|---|
| <viewer> | <...> |

## 2. Trust boundaries

| # | From | To | Data | Code location |
|---|---|---|---|---|
| B1 | <author> | <reader's page> | <Markdown> | <file:line> |

## 3. Threats and decisions

| Boundary | Threat (STRIDE, OWASP ID) | Decision | Owner | Proof (test or command) | Failed before the fix? |
|---|---|---|---|---|---|
| B1 | <script in raw HTML (A05:2025)> | mitigate | <front end> | <test name> | yes |
| B1 | <...> | transfer | <API team> | <what they must guarantee> | n/a |
| B1 | <...> | accept | <who decided> | <reason> | n/a |

Agent or model involved: <no / yes: private data? untrusted content? way out? which leg is broken, and how>

## 4. Boundary

This layer guarantees: <...>. It relies on: <team, control>.

## 5. Still open

| Question | Who settles it |
|---|---|
| <...> | <...> |
