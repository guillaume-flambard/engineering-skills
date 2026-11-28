---
name: security-review
description: Review a diff for security before it is committed or merged, yours or an agent's, and report only findings backed by a reproduction or a line of code. Use before committing or merging a change that renders content, handles URLs, adds a dependency, changes auth, headers, CSP, agent settings or CI, or when asked for a security review of a change.
license: MIT
---

# Security review: read the diff as an attacker would

The review looks for what the change lets someone do that they could not do before. A finding is a concrete input and its wrong result, not a worry. Agents write the risky patterns as easily as anything else, so agent diffs get the same review.

## Inputs

- The decision log, `docs/decision-log.md`: read it first, for the threat model and dependency records this change depends on.
- The diff (`git diff`, the PR), and the threat model if one exists.
- The project's security rules (AGENTS.md, lint config, CSP, settings).
- The checks that already run (lint, tests, build checks).

## Steps

1. **Scope.** Classify the change: user content or URLs rendered; data fetched with the viewer's rights; a new dependency or lockfile change; auth, permissions, headers or CSP; agent settings, hooks, skills, MCP or CI. A change touching none of these gets a one-line review. Done when the class is written.
2. **Search the known sinks.** In the diff and the files it touches: `dangerouslySetInnerHTML`, `innerHTML`, `eval`, `new Function`, `rehype-raw`, a custom `urlTransform`, `href` or `src` from data, `target="_blank"`, `postMessage`, `localStorage` holding tokens, secrets in code or logs, a widened CSP directive. Done when each hit is either safe with a reason or a candidate finding.
3. **Check authorization where data is read or changed.** A new query or mutation: does the server check the viewer per object and per field (`node(id:)` included)? A hidden control is not a check. Done when every new read or write names who enforces it.
4. **Check the supply chain part.** A new dependency or lockfile change goes through `dependency-check`. A new install script, a removed age floor, a widened `allowBuilds` or an exemption is a finding unless justified in the commit. Done when the lockfile diff was read.
5. **Check the agent and CI part.** New allow rules, hooks, skills with scripts, MCP servers, `pull_request_target`, `id-token: write` outside a publish job, caches shared with fork PRs: each one is reviewed as code that runs with someone's rights. Done when each is accepted with a reason or reported.
6. **Prove each finding.** Write the hostile input and the wrong result, ideally as a failing test. A finding with no reproduction is labelled "suspected" and says what would confirm it. Done when every finding is "confirmed" with its reproduction or "suspected" with its missing proof.
7. **Report**, most severe first: what, where (file and line), the reproduction, the fix, and what was not reviewed.

Template: [assets/template.md](assets/template.md).

## Mistakes, and what to do instead

- A list of generic advice. Report only what this diff changes, with a line number.
- "Looks safe" without searching. Run the sink search and paste the hits.
- Trusting green tests. Tests cover what they cover; say which security behaviours have a test.
- Missing the config. A one-word change in a CSP, a settings file or a workflow can matter more than the code.
- Reviewing an agent diff less strictly. Same review, and check the agent did not weaken a guard to make its change pass.

## Ready for the next step when

- [ ] The change is classified, and the gates it needs are in the decision log: a threat model for auth, user content or user code; a dependency check for each new package.
- [ ] The sink search ran on the diff and its files; every hit is resolved.
- [ ] Every new read or write names who authorizes it.
- [ ] The lockfile diff and any new script or exemption were read.
- [ ] Agent, hook, skill, MCP and CI changes were read as code.
- [ ] Each finding is confirmed with a reproduction or marked suspected; confirmed findings are fixed or accepted by the owner.
- [ ] The report says what was not reviewed, and the verdict is logged. No merge until every box is checked.

## Worked example (anonymised, November 2026)

An agent's diff added a Content Security Policy to a Vite build and a check that injects a script into each page and expects it not to run. Sink search: no new sink. The review ran the check against a deliberately broken probe and saw it still pass: the probe read `'window.x' in window` instead of `'x' in window`, so it could never detect a script that ran. Confirmed finding, fixed by also requiring the browser's own CSP violation report for the injected script. Not reviewed: response headers, which the host sets. Full record: [examples/challenge-platform.md](examples/challenge-platform.md).

## Next step

If the review found a class of bug, add a lint rule or a test so the next diff cannot reintroduce it, then update the threat model.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/security-review/](../../evals/security-review/).
