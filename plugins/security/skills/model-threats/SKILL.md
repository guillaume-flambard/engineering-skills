---
name: model-threats
description: Find what could go wrong with a feature before building it, in 30 minutes, and turn each threat into a test or a named owner. Use before coding a feature that renders user content, runs code users upload, calls an API with the viewer's rights, adds a dependency, gives an agent a tool, or touches auth, payments or personal data; or when asked "is this secure?", "threat model", "what could an attacker do".
license: MIT
---

# Threat model: what could go wrong, and what proves it will not

A threat model answers the four questions of the Threat Modeling Manifesto (Adam Shostack's four-question frame): what are we working on, what can go wrong, what are we going to do about it, did we do a good enough job. One page per feature.

## Inputs

- The decision log, `docs/decision-log.md`: read it first.
- The feature as shaped: screens, data it reads and writes, who uses it.
- The stack and its real versions (lockfile, installed tools).
- Who enforces what: front end, API, hosting, workers, the agent setup. Write down what is out of reach.

## Steps

1. **Draw the flow.** List the actors (viewer, author, admin, agent, third party), the data, and every place data crosses a trust boundary: user to page, page to API, API to storage, upload to runner, repository to agent, agent to network. Done when each arrow has a "from" and a "to" a reviewer can find in the code.
2. **Find the threats at each boundary.** Walk the arrows with STRIDE (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege), then with the current OWASP lists: Top 10:2025 for the web, API Security Top 10 for an API, LLM Top 10:2026 and the Agentic Top 10 when a model or an agent is involved. Then the conditions below. Done when every boundary has at least one threat or a line saying why none applies.
3. **Decide per threat.** Mitigate, transfer to its owner (the API, the host, the runner), or accept with a reason. Prefer the control that removes a whole class (a policy that only allows the app's own scripts) over one that blocks one string. Done when every threat has a decision and an owner.
4. **Turn each mitigation into proof.** A test with a hostile input, a command that fails when the control is missing, or a config line a check reads. Write the proof before the fix and watch it fail, then break the control once on purpose and see the proof go red. Done when every "mitigate" row points to a test name or a command.
5. **Write the boundary down** and log the decision: what this layer guarantees, what it relies on others for, and what would change the decision. Done when someone can tell, from the page alone, which team to ask about each transferred threat.

Template: [assets/template.md](assets/template.md). Save it next to the feature, usually `docs/security/threat-model-<feature>.md`.

## Conditions to check

- **If it renders content or URLs written by others**: raw HTML, `javascript:` and `data:` URLs, external images (they leak the reader's address). Check the renderer's defaults and every plugin added.
- **If the product runs code its users upload** (graders, notebooks, plugins): it runs in an isolated sandbox (a microVM or a user-space kernel, not a plain container sharing the host kernel), with no network unless one host is allowed, limits on CPU, memory, time, disk and processes, a read-only base, and no secret in its environment. Hidden test data is not reachable from the submission, and what flows back is a status and a score, never raw error output that can leak the data; submissions per day are capped so the hidden set cannot be probed. The web front end shows statuses and generic reasons; everything else is the runner's.
- **If the API is GraphQL**: authorization per object and per field, `node(id:)` included; depth, alias and cost limits; trusted documents for a first-party client; introspection off in production.
- **If a model or an agent is in the loop**: the lethal trifecta (Simon Willison): private data, untrusted content, a way to send data out. Break one leg.
- **If it needs a secret**: where it lives, who can read it, how it is rotated. Never in the client, a prompt or a command line.

## Mistakes, and what to do instead

- Listing threats from memory. Read the current OWASP edition: the 2025 web list added supply chain at A03.
- "We sanitize input" with no test. Write the hostile input and the assertion.
- A test that cannot fail. Break the control once and see it go red.
- Treating a hidden button as a permission. Authorization lives where the data lives.
- Accepting a risk with no reason. Write why, and who could change the decision.

## Ready for the next step when

- [ ] Every trust boundary is named, with code locations.
- [ ] STRIDE, the current OWASP lists and the conditions above were walked, not recalled.
- [ ] Every threat has mitigate, transfer or accept, and an owner.
- [ ] Every mitigation has a test or a command that failed before the fix.
- [ ] Transferred threats name the team that holds them.
- [ ] The decision is logged. Nothing that touches auth, user content or user code is merged until every box is checked.

## Worked example (anonymised, November 2026)

A platform for technical challenges: its web front end renders pages written by their owners, and the platform scores code participants upload.

- Boundary: page author to every reader's browser. Decisions: raw HTML escaped by the renderer (test with `<img onerror>`); script URLs dropped (five hostile spellings); a Content Security Policy as a second layer (a build check injects a script and expects the browser to refuse it); external images blocked (accepted for now, a product decision for the platform).
- Boundary: upload to runner. Transferred to the backend: sandbox, limits, no network, error output. The front end's part: show the status and a generic reason, never raw scorer output.
- The first version of the CSP proof passed while broken: it read the wrong global. Breaking the control once caught it.
- Full record: [examples/challenge-platform.md](examples/challenge-platform.md).

## Next step

Before adding a dependency the design needs, run `vet-dependency`. Before merging, run `review-security`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/model-threats/](../../evals/model-threats/).
