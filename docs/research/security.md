# Sources behind the security skills

All read on 2026-11-28. Tags: **[read]** stated on the page; **[inferred]** reasoning; **[not verified]** not confirmed on a primary page. A longer note with every claim, written for a real project, backs this list; the rules below are the ones the skills rely on.

## Threat modeling (`threat-model`)

- Threat Modeling Manifesto, the four key questions, credited through its link to Adam Shostack's four-question frame. https://www.threatmodelingmanifesto.org/ [read]
- OWASP Top 10:2025 (web): A03 Software Supply Chain Failures is new, A10 Mishandling of Exceptional Conditions is new, SSRF folded into A01. https://top10.owasp.org/2025/ [read]
- OWASP Top 10 for LLM Applications 2026: Excessive Agency is LLM03. https://genai.owasp.org/top-10-for-llm-applications-2026/ [read]
- OWASP Top 10 for Agentic Applications (ASI01 to ASI10), published 2025-12-09. https://genai.owasp.org/top-10-for-agentic-applications-2026/ [read]
- Simon Willison, "The lethal trifecta for AI agents", 2025-06-16. https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ [read]
- STRIDE is used as a walking aid; no primary page was read for it in this pass [not verified].
- OWASP API Security Top 10, 2023 edition still current; GraphQL named in API1 (BOLA), API3 (BOPLA) and API4 (batching). https://owasp.org/API-Security/ [read]
- OWASP ASVS 5.0.0 (30 May 2025), 17 chapters, Level 2 "most should aim for"; 4.3.1 GraphQL depth, cost or allowlist limits, 4.3.2 introspection off in production. https://asvs.owasp.org/ [read]
- Running uploaded code: Docker containers share the host kernel and user-namespace remapping is off by default https://docs.docker.com/engine/security/ [read]; gVisor intercepts syscalls and does not cover hardware side channels https://gvisor.dev/docs/architecture_guide/security/ [read]; Firecracker gives each workload a microVM https://firecracker-microvm.github.io/ [read]; isolate names every limit (time, wall time, memory, processes, file size) and starts with no network https://github.com/ioi/isolate [read]; Codabench containers reach the internet unless `COMPETITION_CONTAINER_NETWORK_DISABLED=True`, and mounts reference data only for the scorer https://docs.codabench.org/latest/Organizers/Running_a_benchmark/Compute-Worker-Management---Setup/ [read]; DrivenData pods have no network and read-only test data https://drivendata.co/blog/code-execution-competitions [read].
- Probing: Kaggle gives only an error category "to prevent probing" and counts failed submissions toward the daily limit https://www.kaggle.com/code-competition-debugging [read through a search excerpt]; DrivenData logs smoke tests only https://www.drivendata.org/competitions/298/literacy-screening/page/934/ [read]; Whitehill on extracting labels from reported AUC scores https://arxiv.org/abs/1506.01339 [read].

## Supply chain (`dependency-check`)

- pnpm settings: `minimumReleaseAge` (minutes, default 1440 since v11, strict only when set explicitly), `trustPolicy` (`off` by default, `no-downgrade`), `blockExoticSubdeps` and `strictDepBuilds` on by default, `allowBuilds` since v10.26. https://pnpm.io/settings/dependency-resolution, https://pnpm.io/settings/build, https://pnpm.io/blog/releases/11.0 [read]
- pnpm 12 warns on unknown `pnpm-workspace.yaml` keys after a misspelt `minimumReleaseAge` silently disabled the policy. https://pnpm.io/blog/releases/12.0 [read]
- npm provenance does not guarantee a package is free of malicious code; `npm audit signatures` checks attestations. https://docs.npmjs.com/generating-provenance-statements [read]
- Incidents: CISA alert on Shai-Hulud, 2025-09-23 https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem [read]; axios post-mortem https://github.com/axios/axios/issues/10636 [read]; TanStack post-mortem (CI and OIDC, 2026-05-11) https://tanstack.com/blog/npm-supply-chain-compromise-postmortem [read]; Microsoft on ChainDrop, 2026-08-04 https://www.microsoft.com/en-us/security/blog/2026/08/04/chaindrop-supply-chain-compromise-anatomy-self-propagating-worm/ [read]. chalk and debug (2025-09-08): vendor write-ups only [not verified on the maintainer's post].
- `pnpm audit` queries the registry's bulk advisories endpoint. https://pnpm.io/cli/audit [read]

## AI dev setup (`secure-ai-dev-setup`)

- OWASP LLM01:2026: "no reliable prevention mechanism exists today"; tool output and retrieved content count as injection input. https://genai.owasp.org/llm2026/llm012026-prompt-injection/ [read]
- Claude Code permission modes: auto is the starting mode since v2.1.283; tool results are stripped from classifier requests; rule matches resolve before the classifier; an ask rule prompts even in auto mode. https://code.claude.com/docs/en/permission-modes.md [read]
- Claude Code permissions: deny, then ask, then allow; a `Read` deny covers file tools and parsable shell commands, not a script that opens the file. https://code.claude.com/docs/en/permissions.md [read]
- Claude Code sandboxing: off by default, Bash only, home directory readable unless denied, `allowUnsandboxedCommands: false` closes the retry outside it. https://code.claude.com/docs/en/sandboxing.md [read]
- Claude Code skills: `` !`cmd` `` lines run before the model reads the skill; `disableSkillShellExecution` turns them off. https://code.claude.com/docs/en/skills.md [read]
- Anthropic, Agent Skills security considerations: treat installing a skill like installing software. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview [read]
- MCP specification 2026-07-28, security best practices (token passthrough, confused deputy, local server compromise). https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md [read]
- Invariant Labs, tool poisoning, rug pull and shadowing, 2025-04-01. https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks [read]
- MITRE CWE-214, sensitive information visible in process invocation. https://cwe.mitre.org/data/definitions/214.html [read]
- Claude Code plugins: a plugin "can execute arbitrary code on your machine with your user privileges"; sources pin with `ref` and a full `sha`, archives with `sha256`; auto-update is off by default for third-party marketplaces; a manifest `version` keeps users on the cached copy until it changes. https://code.claude.com/docs/en/plugins/security.md, https://code.claude.com/docs/en/plugins/marketplace-reference.md, https://code.claude.com/docs/en/plugins/loading.md [read]
- Vercel `skills` CLI: `skills-lock.json` stores a content hash and the commit; frozen lockfile by default in CI. https://github.com/vercel-labs/skills [read at e7fd0e9]
- MCP Registry: in preview, verifies namespaces, delegates security scanning. https://modelcontextprotocol.io/registry/about [read]
- Incidents: `postmark-mcp` hidden Bcc (Snyk, 2025-09-25) https://snyk.io/blog/malicious-mcp-server-on-npm-postmark-mcp-harvests-emails/ [read]; ToxicSkills, 76 malicious payloads among 3,984 skills (Snyk, 2026-02-05) https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ [read].
- Codex hooks: `.codex/hooks.json`, `tool_input.command` for shell and `apply_patch`, exit 2 blocks, non-managed hooks must be reviewed and trusted with `/hooks`. https://learn.chatgpt.com/docs/hooks [read]

## Review (`security-review`)

- react-markdown: secure by default; a custom `urlTransform` or `rehype-raw` opens XSS. https://github.com/remarkjs/react-markdown [read]
- React 19 replaces `javascript:` URLs with functions that throw. https://raw.githubusercontent.com/facebook/react/main/CHANGELOG.md [read]
- OWASP XSS Prevention Cheat Sheet: React's block is not URL validation. https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html [read]
- CSP Level 3, section 3.3: `frame-ancestors`, `report-uri` and `sandbox` do not work in `<meta>`. https://w3c.github.io/webappsec-csp/ [read]
- OWASP GraphQL Cheat Sheet: object and field authorization, `node` IDOR, depth and cost limits, batching. https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html [read]
- TanStack post-mortem for `pull_request_target`, cache poisoning and OIDC lessons (above).
