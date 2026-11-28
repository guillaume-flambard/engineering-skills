# C. Design by the engineer, growth after launch, AI products: evidence digest

Compiled 2026-11-28 (Europe/Paris). Scope: what a product engineer covers that a lean 7-skill product framework
(product-method router, problem-brief, prioritization, shape-solution, user-test-protocol, metrics-plan,
ship-and-learn) may be missing.

Tags: **[read]** = I opened the source and the claim is in it (some pages were read through a fetch-and-summarize
tool, so wording is paraphrased, not quoted verbatim). **[inferred]** = my synthesis across read sources.
**[not verified]** = seen only in a search snippet or secondary write-up, page not opened. **(secondary)** marks
a source that is not the primary author or owner.

---

## 1. Design done by the engineer, without a designer

### 1.1 What the sources say

**PostHog: engineers design, designers build the kit** [read]
- "No product design within small teams": engineers own features end to end; a Storybook design system lets them
  ship "good-enough quality interfaces" without a designer, because design would block 2-week sprints.
  https://github.com/PostHog/posthog.com/blob/master/contents/handbook/engineering/product-design-process.md
- "Product Design, for Engineers": pick the stage first. v0.1 (parity with known competitors): no designer, use the
  design system. MVP (new thing): find out if users care, ship behind a flag to friendly users. v2 (improving a
  popular feature): work closely with design. Involve design more when the feature is complex or your design
  skill is weak. Main rule: "prefer copying existing UI patterns instead of creating new ones" (muscle memory);
  don't cram one-off custom elements into existing patterns; check with the UX team before deviating.
  https://github.com/PostHog/posthog.com/blob/master/contents/handbook/engineering/product-design.md
- "How to do product, as an engineer": good product engineers ship fast, check usage, follow up, descope; bad ones
  "Consider research something that takes two weeks rather than two hours", don't track usage, never remove
  features. https://github.com/PostHog/posthog.com/blob/master/contents/handbook/engineering/product-engineering.md

**NN/g: heuristics, IA, prototypes, microcopy, forms, states** [read]
- 10 usability heuristics (Jakob Nielsen, 1994, last reviewed 30 Jan 2024): visibility of system status; match
  with the real world; user control and freedom; consistency and standards; error prevention; recognition rather
  than recall; flexibility and efficiency; aesthetic and minimalist design; help users recognize, diagnose,
  recover from errors; help and documentation. https://www.nngroup.com/articles/ten-usability-heuristics/
- IA vs navigation (Jen Cardello, 2014): IA is the hidden structure (content identification, organization,
  labeling); navigation is the visible UI on top. Don't pick a navigation layout for looks. Card sorting and tree
  testing are not covered in that article. https://www.nngroup.com/articles/ia-vs-navigation/
- Low vs high fidelity prototypes (Kara Pernice, 2016): fidelity has three axes (interactivity, visuals,
  content). Low fidelity is faster to change, and users and stakeholders criticise it more freely.
  https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/
- Wireflows (Page Laubheimer, 2016): screens plus arrows from the clicked hotspot to the result, including
  feedback (confirmation, error). Suited to apps with few screens whose content changes.
  https://www.nngroup.com/articles/wireflows/
- UX writing study guide (Anna Kaley, 2024, reviewed Aug 2026): plain language, concise, front-load, consistent
  voice and tone, labels that say what happens ("Learn more" discouraged).
  https://www.nngroup.com/articles/ux-writing-study-guide/
- Web form guidelines (Kathryn Whitenton, 2016): 10 rules, including minimise fields, one column, no placeholder
  as label, mark optional fields, state input rules up front, no Reset button, errors specific and not by colour
  alone, keep the user's data. https://www.nngroup.com/articles/web-form-design/
- Error messages (Neusesser and Sunwall, 2023): near the problem, hard to miss but not colour-only, severity
  matched to impact, plain and specific, suggest next step, keep input, offer one-click fixes.
  https://www.nngroup.com/articles/error-message-guidelines/
- Empty states (Kate Kaplan, 2021): never totally empty; don't show "No records" while still loading; explain what
  will appear and give a direct path to populate it.
  https://www.nngroup.com/articles/empty-state-interface-design/
- Progress indicators (Katie Sherwin, 2014): immediate feedback on action; indicator past about 1 s; spinner for
  2 to 10 s; percent-done beyond 10 s; avoid static "Loading...".
  https://www.nngroup.com/articles/progress-indicators/

**W3C WAI: what to check at design time** [read]
- WCAG 2.2 became a Recommendation on 5 Oct 2023; 9 new criteria; 4.1.1 Parsing removed. The ones an engineer
  decides at design time: 2.4.11 Focus Not Obscured (AA, sticky headers and cookie bars), 2.5.7 Dragging Movements
  (AA, single-pointer alternative), 2.5.8 Target Size Minimum (AA, 24x24 CSS px or spacing), 3.2.6 Consistent Help
  (A), 3.3.7 Redundant Entry (A, don't re-ask in the same flow), 3.3.8 Accessible Authentication Minimum (AA, no
  memory or transcription puzzles at login without an alternative).
  https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
- WAI Easy Checks (updated 9 Aug 2023, a revision was announced): page title, alt text, headings, contrast, text
  resize, keyboard access and visible focus, form labels and errors, moving or flashing content, media
  alternatives, basic structure with styles off. Caveat on the page: passing them does not mean accessible.
  https://www.w3.org/WAI/test-evaluate/preliminary/

**Design systems: reuse before create** [read]
- NN/g Design Systems 101 (Therese Fessenden, 2021, reviewed Aug 2026): style guide + component library + pattern
  library + the people who maintain it; adopt or adapt before building; customising an existing system erodes
  its value; a full system rarely pays off for an early prototype. https://www.nngroup.com/articles/design-systems-101/
- GOV.UK Design System contribution criteria: a new component must be **useful** (evidence many teams need it)
  and **unique** (doesn't duplicate an existing one, or is proven better) before it is proposed; **usable,
  consistent, versatile** before publication.
  https://design-system.service.gov.uk/community/contribution-criteria/ ; search the backlog first:
  https://design-system.service.gov.uk/community/propose-a-component-or-pattern/

**Vercel Web Interface Guidelines** [read]
- Checklist (interactions, animations, layout, content, forms, performance, design). Examples: keep submit enabled
  until the request starts; focus the first error on submit; delay spinners ~150 to 300 ms and keep them ~300 to
  500 ms; "design empty, sparse, dense, and error states"; name icon-only buttons; respect reduced motion. Ships as
  an AGENTS.md and as the `web-design-guidelines` agent skill. https://github.com/vercel-labs/web-interface-guidelines

### 1.2 Minimum design artifact before code [inferred from the sources above]
One page per user-facing change, kept with the shape-solution output:
1. **Job and entry point**: who arrives, from where, with what intent (one sentence).
2. **Wireflow** of the happy path (NN/g wireflow: screen, hotspot, result, feedback), low fidelity.
3. **State table** per screen or component: empty (first use, no results, cleared), loading (thresholds), partial or
   sparse, dense or overflow (long text, 100+ items), error (recoverable, total failure), success (confirmation),
   permission or offline where relevant. Sources: NN/g empty states, progress, errors; Vercel "design empty,
   sparse, dense, and error states"; Anthropic design-handoff lists the same states.
4. **Components used** from the existing system, with any new one justified against "useful + unique".
5. **Copy**: button labels, empty-state text, error text, written in the artifact, not left to code time.
6. **Design-time a11y checks**: keyboard path and focus order, visible focus not obscured, target size 24 px,
   contrast, labels on every field, no colour-only signal, no drag-only action.
7. **Heuristic pass**: the 10 heuristics as a 5-minute self-review on the wireflow.

### 1.3 Common mistakes [read where cited, else inferred]
- Building a one-off component because it is convenient (PostHog warns against it) [read].
- Designing only the happy path; "No records" flashing during load (NN/g) [read].
- Placeholder used as label, errors in red only, wiped form on error (NN/g forms/errors) [read].
- Auditing against WCAG 2.1 only: misses 2.5.8, 2.4.11, 3.3.7, 3.3.8 [read: the Anthropic `accessibility-review`
  skill still targets "WCAG 2.1 AA" and cites 2.5.5 44x44, which is a AAA criterion; WCAG 2.2 AA is 24x24].
  https://github.com/anthropics/knowledge-work-plugins/blob/main/design/skills/accessibility-review/SKILL.md
- Polishing high-fidelity mocks before the flow is tested (NN/g fidelity) [inferred].

### 1.4 Existing skills that already cover parts [read: repo listings]
- Anthropic `knowledge-work-plugins/design`: accessibility-review, design-critique, design-handoff, design-system
  (audit / document / extend), research-synthesis, user-research, ux-copy. There is **no journey-mapping skill** in
  that folder (checked 2026-11-28 via GitHub API). https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills
- Vercel `web-design-guidelines` skill (code review against the guidelines) in
  https://github.com/vercel-labs/agent-skills

---

## 2. Growth after launch

### 2.1 What the sources say

**Activation: define it from retention, not from intuition** [read]
- PostHog, "How we found our activation metric" (Raquel M Smith, 28 Nov 2024): activation = "a set of actions a new
  user performs that correlate with greater retention". Method: list candidate "hook" events; build 5 to 10 groups
  of 3 to 5 events including counts (5 replays vs 1); query retention per group; compare with average retention.
  Result for replay: watched 5+ replays and set a filter once. Counter-example: inviting teammates did not predict
  retention, so they stopped optimising it.
  https://github.com/PostHog/posthog.com/blob/master/contents/product-engineers/activation-metrics.mdx
- PostHog handbook, per-product activation: three stages (product intent, activation criteria met within ~14 to 30
  days, still using at 3 months). The trade-off: enough orgs must activate and those who do must retain; "If you
  pick a activation definition where only 1% activate, and 100% of those 1% retain, your activation metric is too
  narrow". Definitions live in SQL so they are visible and easy to change.
  https://github.com/PostHog/posthog.com/blob/master/contents/handbook/growth/growth-engineering/per-product-activation.md
- Lenny Rachitsky and Yuriy Timen, "What is a good activation rate" (25 Oct 2022), 500+ products: average 34%,
  median 25%; SaaS only average 36%, median 30%; GOOD = 60th percentile, GREAT = 80th. A good milestone is
  predictive (activated users retain at least 2x better) and actionable; confirm causality by experiment.
  https://www.lennysnewsletter.com/p/what-is-a-good-activation-rate
- Reforge setup / aha / habit moments: Reforge's own guide page did not render for me. The three-moment model and
  "define the habit moment first, then aha, then setup" come from a course recap (secondary) and a search
  summary. [not verified] https://www.reforge.com/guides/defining-the-retention-funnel ;
  https://www.conordewey.com/blog/reforge-engagement-retention/ (secondary)
- Elena Verna: activation measured too early (stopping at setup) is the common mistake; in B2B include
  distribution within the account. [not verified, search snippet] https://www.elenaverna.com/p/hey-b2b-i-bet-you-are-measuring-activation

**Retention curves and cohorts** [read]
- PostHog retention insight: start (cohortizing) event + return event; recurring vs first-time retention; period 0
  is 100%; retention says whether users came back, stickiness says how often.
  https://posthog.com/docs/product-analytics/retention
- Amplitude usage interval: the median gap between repeats of the critical event gives the natural retention
  window (e.g. 4 days in their example); use it to set custom retention brackets.
  https://amplitude.com/docs/analytics/charts/retention-analysis/retention-analysis-interpret-usage
- Amplitude, "The 7% Retention Rule" (Michele Morales, 30 Sep 2025), from its 2025 benchmark of 2,600+ companies:
  7% day-7 return puts a product in the top 25%; 69% of top day-7 performers were also top 3-month performers.
  Vendor data. https://amplitude.com/blog/7-percent-retention-rule
- Amplitude retention-curve explainer: a curve that flattens means a retained core; day 1 and week 1 reflect
  onboarding, month 3+ reflects habit. [not verified, search snippet]
  https://amplitude.com/explore/analytics/retention-curve
- Lenny Rachitsky and Casey Winters, "What is good retention" (9 Jun 2020), 20 practitioners: 6-month user
  retention GOOD/GREAT: consumer social 25/45%, consumer transactional 30/50%, consumer SaaS 40/70%, SMB/mid-market
  SaaS 60/80%, enterprise SaaS 70/90% (the post also says 75% in one place).
  https://www.lennysnewsletter.com/p/what-is-good-retention-issue-29

**Funnels and session replay as a routine** [read]
- PostHog funnels: conversion window, step order (sequential, strict, any); click a step to see people who
  converted or dropped, then watch their sessions. https://posthog.com/docs/product-analytics/funnels
- PostHog "How to watch recordings": open recordings straight from a funnel step for converted vs dropped users;
  filter, playlists, comments-as-tasks, AI triage ("find sessions where users dropped off during checkout").
  https://github.com/PostHog/posthog.com/blob/master/contents/docs/session-replay/how-to-watch-recordings.mdx
- PostHog engineer routine after shipping: staggered rollout, "check if the thing you just built is being used.
  Remember to add some events", session replay, interviews, support, listen to the internet.
  (product-engineering.md, linked above)

**Feature flags and staged rollouts** [read]
- Feature Toggles, by Pete Hodgson on martinfowler.com (2016 to 2017; often attributed to Fowler, the
  author is Hodgson): four categories (release: days to weeks, static; experiment: per-user, weeks; ops: kill
  switches, fast to flip; permissioning: long-lived). Toggles are inventory with a carrying cost: add a removal
  task when creating one, expiry dates or "time bombs", cap the count. Test the shipping config and the all-off
  fallback; put decisions behind a decision object, not scattered ifs.
  https://martinfowler.com/articles/feature-toggles.html
- PostHog flag best practices: 5 to 10% first, then widen; developer, internal, beta, everyone; name by purpose;
  treat `undefined` as "not evaluated yet", not false; safe defaults; remove flags at 100% with no targeting.
  https://posthog.com/docs/feature-flags/best-practices
- LaunchDarkly guarded rollouts: traffic increases step by step while chosen metrics are watched with sequential
  testing; on regression it pauses, notifies, and can roll back automatically. Paid plans only; one guarded rollout
  or experiment per flag per environment. https://launchdarkly.com/docs/home/releases/guarded-rollouts

**Closing the feedback loop; support as product input** [read]
- PostHog: every piece of feedback is "a gift"; respond fast (they cite ~20x response rate if within minutes);
  close the loop with a PR, a roadmap item the user can follow, or a reason why not.
  (product-engineering.md, linked above)
- PostHog user-feedback handbook: recruit via in-app survey to a static cohort (14-day survey wait period, 20 to 30%
  rollout on big cohorts), record with consent, after the call: summary, GitHub issues linked to the person profile,
  reward, follow-up message with the issue links; everyone joins at least one user call a month.
  https://github.com/PostHog/posthog.com/blob/master/contents/handbook/product/user-feedback.md
- PostHog Support Hero: one engineer per team per week handles tickets; fix widespread bugs, "improve confusing UX
  even when it isn't a true bug", log feature requests, update docs when the feature exists.
  https://posthog.com/handbook/engineering/operations/support-hero
- PostHog feature ownership: every bug or request for a feature is looked at by its owner, who may decide not to do
  it. https://github.com/PostHog/posthog.com/blob/master/contents/handbook/engineering/feature-ownership.md

### 2.2 Steps a growth-after-launch routine needs [inferred]
1. Before launch: name the activation hypothesis (event set + count + window) and the return event; instrument both.
2. Roll out behind a release flag: self, internal, 5 to 10%, beta, all; a guardrail metric per step.
3. Week 1: funnel from entry to activation; watch 10 to 20 replays of drop-offs at the worst step; log issues.
4. Week 2 to 4: test 5 to 10 candidate activation definitions against 30-day or 3-month retention; keep the one
   balancing reach and prediction (at least 2x retention lift).
5. Monthly: cohort retention curve by signup month; check it flattens; compare cohorts before and after changes.
6. Continuous: support tickets and feedback tagged to the feature; every item closed with PR, issue link, or reason.
7. Remove the release flag when at 100%; record the decision.

### 2.3 Common mistakes
- Activation picked by intuition (invite teammates) instead of retention correlation [read: PostHog].
- Definition so narrow that 1% activate [read: PostHog handbook].
- Setting activation at signup or too late [read: Lenny 2022].
- Judging retention on a window that doesn't match the natural usage interval [inferred from Amplitude].
- Flags never removed; testing only the "on" path [read: Hodgson].
- Treating an unevaluated flag as false, causing flicker [read: PostHog].
- Feedback collected but never answered [read: PostHog].
- Reading benchmarks as targets regardless of business type (Lenny: lower retention is acceptable early, low CAC,
  non-venture) [read].

---

## 3. AI-powered products (LLM features), 2025 to 2026

### 3.1 What the sources say

**Success criteria first (Anthropic)** [read]
- Criteria must be specific, measurable, achievable, relevant; most use cases need several at once. Dimensions:
  task fidelity incl. edge cases, consistency, relevance and coherence, tone, privacy, context use, latency, price.
  Example of a good criterion: F1 >= 0.85 on a 10,000-item held-out set, 99.5% non-toxic, 90% of errors
  "inconvenience" not "egregious", 95% under 200 ms.
  https://platform.claude.com/docs/en/test-and-evaluate/define-success
- Eval design: task-specific (mirror the real distribution, include irrelevant, long, harmful, ambiguous inputs),
  automate grading, "prioritize volume over quality"; grade by code first, LLM for judgement, humans sparingly; use
  a different model as grader, constrain its output, fail loudly on unexpected values.
  https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
  (Note: Anthropic favours volume; Husain and Yan favour careful human labels first. Not contradictory: labels to
  align judges, volume to run them.) [inferred]

**OpenAI evaluation best practices** [read]
- Steps: define objective, collect dataset (production, expert, synthetic...), define metrics, run and compare,
  evaluate continuously. Anti-patterns: generic metrics only (perplexity, BLEU), data unlike production, "vibe-based"
  evals, evals only after shipping, judges not calibrated on humans. Judges: pairwise or pass/fail, watch position
  and verbosity bias. Agents: add tool-selection and argument-precision evals; multi-agent: handoff accuracy.
  https://developers.openai.com/api/docs/guides/evaluation-best-practices
- The same page states the hosted Evals platform is being deprecated (read-only from 31 Oct 2026, shutdown
  30 Nov 2026). The practices stand; don't build a skill around that product. [read]

**Hamel Husain (and Shreya Shankar): error analysis first** [read]
- Evals FAQ (page shows Sept 2026 as published date): error analysis is "the most important activity"; open coding
  on traces, then axial coding into a failure taxonomy with counts; start with ~100 diverse traces, code the first 30
  yourself, stop at saturation; binary pass/fail over Likert; one "benevolent dictator" domain expert; generic
  metrics (helpfulness, ROUGE, BERTScore) mislead; one narrow LLM judge per failure mode, validated on a held-out
  labelled split with TPR and TNR; synthetic data from structured dimensions; they spend 60 to 80% of dev time on
  error analysis and evals; a 100% pass rate means the eval is too easy. https://hamel.dev/blog/posts/evals-faq/
- Field guide (24 Mar 2025): build a custom data viewer; domain experts write prompts; synthetic inputs not outputs;
  roadmap counted in experiments, not features. Example: date handling 33% to 95% via error analysis.
  https://hamel.dev/blog/posts/field-guide/

**Eugene Yan** [read]
- Patterns for LLM systems (30 Jul 2023): evals, RAG, fine-tuning, caching, guardrails, defensive UX (set
  expectations, easy dismissal, attribution, careful with chat), user feedback (explicit thumbs/regenerate vs
  implicit accept, edit, ignore). https://eugeneyan.com/writing/llm-patterns/
- Task-specific evals (31 Mar 2024): per task metrics (classification: precision/recall; summarisation: NLI
  consistency; translation: chrF/COMET); LLM judges were unreliable for subtle checks then; go binary; human eval is
  the gold standard. https://eugeneyan.com/writing/evals/
- "An LLM-as-Judge Won't Save The Product" (20 Apr 2025): eval-driven development; observe, annotate (aim 50:50
  pass/fail), hypothesise, experiment, measure; keep humans sampling in production.
  https://eugeneyan.com/writing/eval-process/
- "Product Evals in Three Simple Steps" (23 Nov 2025): label 200+ samples with 50 to 100 failures, binary labels
  (win/lose/tie for pairwise), 75/25 align/test split, one evaluator per dimension, prioritise recall on the fail
  class, Cohen's kappa 0.4 to 0.6 substantial, >0.7 excellent; run the harness on every config change.
  https://eugeneyan.com/writing/product-evals

**Teresa Torres: evals as a discovery habit** [read]
- "Building My First AI Product: 6 Lessons" (20 Aug 2025): start from AI-shaped opportunities; prototype with
  off-the-shelf models and an opt-in beta group; chat is not always the UI, workflows vs agents; evals grounded in
  error analysis; continuous investment; data responsibility. She reviews ~60 traces every week or two and updates a
  failure taxonomy. Traces become a discovery input, the loop mirrors continuous discovery.
  https://producttalk.org/2025/08/ai-playbook
- Further Product Talk material (not opened): interview-coach evals transcript (Sep 2025), "AI Evals: A Hands-On
  Guide for Product Teams", podcast episodes on criteria drift and "measure technology performance, customer value
  and business value". [not verified] https://www.producttalk.org/interview-coach-evals/ ;
  https://www.producttalk.org/defining-what-good-looks-likes-all-things-product-podcast-with-teresa-torres-petra-wille/

**Product metrics, UX and guardrails for AI features**
- Latency: baseline latency and time to first token (TTFT); reduce by model choice, shorter prompt and output,
  streaming; optimise quality first, then latency (Anthropic) [read].
  https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency
- Hallucination guardrails: allow "I don't know", extract quotes first, cite and retract unsupported claims,
  best-of-N consistency, restrict to provided documents (Anthropic) [read].
  https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
- User corrections as a metric: GitHub's study (Ziegler et al., MAPS 2022, 2,000+ Copilot users) found the
  acceptance rate of shown suggestions was the usage measure best correlated with perceived productivity
  (rho = 0.24) [not verified: search summary of the paper; abstract not opened]. https://arxiv.org/abs/2205.06537
- Microsoft, 18 Guidelines for Human-AI Interaction (Amershi et al., CHI 2019) [read: names]: initially (G1 make
  clear what the system can do, G2 how well); during interaction (G3 to G6, incl. mitigate social biases); when wrong
  (G7 efficient invocation, G8 efficient dismissal, G9 efficient correction, G10 scope services when in doubt, G11
  make clear why); over time (G12 to G18, incl. G15 encourage granular feedback, G17 global controls, G18 notify
  about changes).
  https://www.microsoft.com/en-us/research/group/customer-insights-research/articles/guidelines-for-human-ai-interaction-eighteen-best-practices-for-human-centered-ai-design/
- Google PAIR, Errors + Graceful Failure [read]: error types (system limitation, context, background); what counts
  as an error depends on the user; stakes matter; return control to the user; feedback options in errors and next
  to output; monitor support, social, in-product metrics. https://pair.withgoogle.com/chapter/errors-failing/

### 3.2 Steps an AI-feature skill needs [inferred from 3.1]
1. **Is it AI-shaped?** Opportunity where errors are tolerable or catchable; name the cost of a wrong answer (PAIR
   stakes; Torres lesson 1).
2. **Success criteria** in Anthropic form: several dimensions, each with a number and a test set (quality, safety,
   latency p95 and TTFT, cost per task, refusal or abstention rate where relevant).
3. **Prototype** with an off-the-shelf model and log full traces from day 1 (with user consent, Torres lesson 6).
4. **Error analysis**: ~100 traces (synthetic from dimensions if no traffic), open then axial coding, counted
   taxonomy, one domain-expert owner.
5. **Evals per top failure mode**: code assertions first; else one binary LLM judge per mode, aligned on 200+ labels
   with enough failures, held-out TPR/TNR or recall on fail and kappa reported.
6. **Defensive UX**: expectations stated, easy dismissal and correction, attribution or citations, fallback when the
   model fails or abstains (Yan, HAX G1, G2, G8, G9, PAIR).
7. **Ship behind a flag** to an opt-in beta; product metrics: task success, accept / edit / regenerate / dismiss
   rates, thumbs, abstentions, latency, cost; guardrail metrics on safety or escalations.
8. **Continuous loop**: weekly trace review (Torres ~60), new failure modes become evals, run the harness on every
   prompt, model or retrieval change; re-align judges when criteria drift.

### 3.3 Common mistakes
- Generic metrics (helpfulness, ROUGE) or off-the-shelf benchmarks as the quality signal [read: Husain, Yan, OpenAI].
- Buying an eval tool or adding an LLM judge before looking at data [read: Yan 2025, Husain].
- Likert 1 to 5 judges with no human alignment [read: Husain, Yan, OpenAI].
- Labelled set with too few failures [read: Yan 2025].
- Defaulting to a chat interface [read: Yan 2023, Torres].
- Evals written after launch, or seen as a one-off [read: OpenAI, Torres].
- Optimising latency before quality is known [read: Anthropic].
- Logging traces without telling users [read: Torres].
- Chasing a 100% pass rate [read: Husain].

### 3.4 Existing skills or tools that cover parts
- Langfuse publishes bundled agent skills through its MCP server (not inspected)
  [not verified for content].
- No well-known public skill found here that covers the whole error-analysis to evals to product-metrics loop for
  product engineers [inferred; not an exhaustive search].

---

## 4. Gaps and caveats in this digest
- Reforge's own guide, Amplitude's retention-curve explainer, Elena Verna's post, the Copilot paper and further
  Product Talk pages were not opened: their claims are tagged [not verified].
- PostHog pages were read raw from the GitHub repo (master, 2026-11-28); the rendered site may differ slightly.
- Card sorting and tree testing (IA validation) were not researched; NN/g's IA article does not cover them.
- Several pages were read through a summarising fetch tool; numbers were cross-checked where two sources agreed,
  otherwise taken as reported.
