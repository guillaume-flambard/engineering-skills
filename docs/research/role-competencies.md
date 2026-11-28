# Product Engineer: competency map (product and design side)

Research date: Saturday 28 November 2026, about 16:30 Paris time.
Tags: **[read]** = I read it in the source at the URL given. **[inferred]** = my own reading or grouping of what I read. **[not verified]** = seen secondhand or not opened.

## Verdict first

- 25 Product Engineer postings (22 companies, dated 2025-07 to 2026-11) were read in full and coded by hand. 14 public ladders, handbooks or reference texts were read. One source failed (CircleCI matrix, see "Failures").
- The job, as postings describe it, is **end-to-end ownership of a user-facing problem**: talk to users, shape the problem, make UX calls with taste, ship fast in small steps, follow up after launch. Collaboration with PM and design as a peer is the second most frequent item.
- Postings almost never name a method. **0/25** mention RICE, OKRs, personas, jobs to be done, usability tests, user interviews by that name, hypotheses, appetite or A/B tests [read, keyword search over the 25 texts plus full reading].
- AI is now a phase of its own: 12/25 build LLM or agent features, 8/25 ask the engineer to prove AI output quality (evals) [read].

## How the counts were made

- Postings were pulled on 2026-11-28 from the public job-board APIs of Ashby (`api.ashbyhq.com/posting-api/job-board/<org>`), Greenhouse (`boards-api.greenhouse.io/v1/boards/<org>/jobs?content=true`) and Lever. I queried about 150 company boards. Titles matching "product engineer" or "product engineering" were kept. Date = the board's `publishedAt` / `first_published` field.
- From 77 matches I kept 25 postings: one per company where there were duplicates by location, a second one only when the posting is materially different (an AI variant at Intercom, Linear, Plain). Design Engineer, hardware "design engineer" and manager postings were left out of N (see "What is NOT part of the role").
- Each posting was read in full and coded by me, single pass, single coder. The coding is therefore **[inferred]**: a competency counts when the posting states it as a responsibility or requirement, not when it appears only in company boilerplate. Rule for "talk to users": the posting must say talk to, work directly with, engage with, observe or "stay close to" users. "Understand our customers" alone does not count.
- The posting texts and the tally were kept locally by the author and are not published here.
- **Sample bias** [inferred]: companies on Ashby/Greenhouse, mostly VC-backed SaaS and AI companies in London, Paris, Berlin, US. Welcome to the Jungle and YC Work at a Startup were **not read** (their pages are client-rendered and no API was tried). French postings: Alan, Qonto, lemlist only.

## Competency table

N = 25 postings. Ladder codes are listed at the end of this section.

### 1. Strategy

| Competency | Short definition | Postings (n/25) | Ladders that mention it | Example sources |
|---|---|---|---|---|
| Shape product direction, decide what to build | Contribute to or own the roadmap of an area; decide what is worth building and what to stop | 9/25 (Alan, Anthropic, Ashby, Granola, incident.io, Intercom AI, Plain, Qonto, Render) | PH-what ("set roadmap and priorities"), PH-small (team lead has final say), DBX (short-term goals with manager), SB (teams set their own hypotheses) | Qonto: "acting as the product manager of the tool" [read] https://jobs.ashbyhq.com/qonto/b822acb0-0283-408b-9d45-6ea6e4a2d666 ; Anthropic: "Decide what to build by talking to learners" [read] https://job-boards.greenhouse.io/anthropic/jobs/5389305008 |
| Outcome orientation | Judge your work by user and business impact, not by code elegance | 8/25 (Alan, Anthropic, Attio, Intercom, n8n, Plain, Plain AI, Polar) | PH-what (outcomes over implementation), PO trait 8, DBX ("greatest customer impact") | Plain: measure quality "by the end experience of users, not the abstractions" [read] https://jobs.ashbyhq.com/plain/11251278-77a8-475a-afa6-aa62e0a2a1df |
| Business understanding | Know how the business makes money, its funnel and goals; optimise for them | 3/25 (Alan, Attio, Harvey) | PO trait 2, PH-skills ("How software businesses work": PMF, ICP, retention, activation), PH-hb (prioritise on company strategy), DBX, SB, SVPG (PM "business" knowledge) | Alan: "conversion funnels, marketing metrics" [read] https://jobs.ashbyhq.com/alan/1b8c1b77-5259-4dfc-bb01-b7c970664bd6 |

### 2. Discovery

| Competency | Short definition | Postings | Ladders | Example sources |
|---|---|---|---|---|
| Direct contact with users | Talk to, observe or work with users and customers yourself | 12/25 (Alan, Anthropic, Ashby, Baseten, Causal, Granola, incident.io, n8n, OpenAI, Plain, Polar, Qonto) | PH-hb (interviews, "Write down every interview"), PH-small ("A small team is responsible for talking to users"), PH-what, PH-support, LM build-with-users, MZ L2 ("Works with users"), DBX (customer insights), Lenny/Walter (observe people using products) | Granola: "Everyone talks to users" [read] https://jobs.ashbyhq.com/granola/beb98f7b-a6c8-4949-a0c1-1ac963dfa449 ; incident.io: calls and Slack threads with customers [read] https://jobs.ashbyhq.com/incident/b4edacb2-1008-476f-9b96-d5c9f39b81a9 |
| Problem shaping | Turn vague needs or requests into a clear problem and scope before building | 12/25 (Anthropic, Ashby, Baseten, Causal, Granola, incident.io, Linear, Linear AI, n8n, OpenAI, Plain, Qonto) | LM (treat feature requests as problem signals; assignee proposes the solution), MZ L3 ("Differentiates between user needs and desires"), DBX ("heart of the problem"), PO trait 3 (curiosity about "why?") | Linear: "help to shape the problem, not just implement a solution" [read] https://jobs.ashbyhq.com/linear/0c7c2e26-0a98-42cf-a47c-9a3999fb513b ; Qonto: "run 5 whys" [read] |
| Proactive ideas and opinions | Spot opportunities and hold real opinions on what should be built | 7/25 (Ashby, Attio, Baseten, Granola, incident.io, Plain, Polar) | PO trait 1, PH-hb ("Can easily propose ideas"), SB (founder mindset) | Baseten: "contributing ideas rather than just implementing specs" [read] https://jobs.ashbyhq.com/baseten/7428d7cc-36d7-4d02-b19a-bd558fba6751 |
| Feedback into improvements | Read and route user feedback, change the product because of it | 4/25 (Anthropic, incident.io, Polar, Qonto) | PH-hb ("Closing the loop"), PH-skills (root causes of feedback), RS (tell requesters before wide release), SB (feedback routed to the owning team) | Anthropic: "point to something you changed because of what you learned from them" [read] |
| Competitive research | Study competitors and the industry | 1/25 (Ashby) | PH-what ("competitive landscape"), PH-design (v0.1 = parity with competitors), SVPG (industry knowledge) | Ashby: "research competitors, write product specs, make wireframes" [read] https://jobs.ashbyhq.com/Ashby/751768c6-8d97-4e91-a57d-6b85ce4b5a37 |

### 3. Prioritisation

| Competency | Short definition | Postings | Ladders | Example sources |
|---|---|---|---|---|
| Prioritise by impact, product/engineering trade-offs | Weigh requests, make trade-off calls, know what not to build | 5/25 (Attio, Baseten, Harvey, Plain AI, Polar) | PO trait 5 (tradeoffs upfront), PO trait 6 (edge cases by impact vs effort), PH-hb, MZ L3/L5, DBX | Polar: "knowing what not to build" [read] https://jobs.ashbyhq.com/polar/d2f09190-24ec-444f-8642-98596af4a793 ; Harvey: "prioritize ruthlessly" [read] |
| Scoping and slicing | Cut work to the smallest valuable slice, ship in phases | 5/25 (Anthropic, Baseten, Causal, n8n, Qonto) | PH-hb ("Descope it as much as possible"), LM scope-projects (1 to 3 weeks, 1 to 3 people), RS (v0, smallest PR) | Baseten: "Ship in phases ... instead of betting on a single big launch" [read] |

No posting names a prioritisation framework (RICE, ICE, MoSCoW, Kano): 0/25 [read].

### 4. Design

| Competency | Short definition | Postings | Ladders | Example sources |
|---|---|---|---|---|
| UX taste and polish | Care about UX, speed and polish; push back when it feels wrong | 11/25 (Alan, Anthropic, Attio, Granola, Harvey, Hex, Linear, Linear AI, Plain, Polar, Watershed) | PH-skills ("competent frontend developer with taste"), PH-design, VC, MZ L2 (UX principles, form design) | Same sentence in Linear and Granola: care about "UX, speed and polish" and "push back when something doesn't feel right" [read] |
| Make design decisions on the solution | Design flows, interfaces, copy; own the UI decisions of a feature | 9/25 (Anthropic, Ashby, Baseten, Causal, Hex, incident.io, Plain, Polar, Watershed) | PH-what ("Make design decisions"), PH-design (own wireframes/mockups, copy existing patterns, involve designers for v2 or complex work), VC | Plain: "from infrastructure decisions to feature design to button copy" [read]. Caveat: in Anthropic and Baseten "design" may mean technical design [inferred] |
| Prototype and show early | Build a rough version and put it in front of users or the team | 7/25 (Ashby, Causal, Granola, Hex, incident.io, Intercom AI, Linear AI) | PH-what (prototype, experiment, iterate), PO trait 7 (quick validation cycles), MZ L3 (prototypes with designers and researchers), VC (prototype in code) | incident.io: share work "when it's about 70% done" [read] |
| Write specs and design docs | Write the product spec, design doc or requirements doc | 4/25 (Anthropic, Ashby, incident.io, Railway) | LM (project owner writes the spec; everyone writes their own issues; no user stories), PH-skills ("How to write well": RFCs, plans), Ashby (PMs hand off problem briefs, engineers write specs) | Railway: "Engineering Requirement Documents ... to monitoring its success" [read] https://jobs.ashbyhq.com/Railway/5f51771e-339f-49f9-8da2-e3c7179c7bad |
| Accessibility | Build and test for assistive technology | 0/25 | MZ L2/L3 (keyboard and screen-reader testing), VC | [read] Monzo web framework https://raw.githubusercontent.com/monzo/progression-framework/master/frameworks/engineering/web.md |

Wireframes appear in 1/25 postings (Ashby). Figma is never a requirement (0/25) [read].

### 5. Delivery

| Competency | Short definition | Postings | Ladders | Example sources |
|---|---|---|---|---|
| End-to-end ownership | Own a feature from idea or problem through build, launch and iteration | 21/25 (all except Attio, Intercom, Intercom AI, Watershed) [read] | PO trait 8, PH-hb, PH-what, SB (founder mindset), RS, VC, DBX IC3 ("I own and deliver projects") | Anthropic: "scope with stakeholders, design, build, ship, measure and operate" [read] |
| Autonomy in ambiguity, little process | Work without heavy PM overhead or sprint ceremony; decide with incomplete information | 13/25 | PH-hb (build "without lots of internal meetings"), SB, Ashby (minimal process), LM | Linear: "Comfortable working without heavy PM overhead" [read] |
| Ship fast, iterate in small steps | Bias to action, frequent releases, early feedback | 11/25 | PH-hb ("Ship quickly"), LM (momentum, launch and keep launching), RS (tiny iterations daily), SB ("Default to action") | Granola: "Ship daily experiments to our internal app" [read] |
| Balance speed and quality | Choose when to iterate fast and when to invest in quality | 5/25 (Ashby, Attio, Legora, Plain, Polar) | LM ("lost art of building true quality software"), VC (polish) | Ashby: "strike the right balance between speed and quality" [read] |
| Operate what you ship | Production quality, on-call, safe rollouts | 5/25 (Anthropic, Causal, OpenAI, Railway, Render) | PH-skills ("How to safely test in production"), RS (deploy separate from release, feature flags), PH-support | OpenAI: "Own production quality: testing, safe rollouts, observability" [read] |
| Docs, changelog, launch notes | Update docs, write changelog / knowledge-base entries for what you ship | 0/25 | RS ("How we ship new features": changelog post, KB article, docs check), SB (docs owned by the team that built the feature) | [read] https://resend.com/handbook/engineering/how-we-ship-new-features.md ; https://supabase.com/blog/who-we-hire |

### 6. Measurement

| Competency | Short definition | Postings | Ladders | Example sources |
|---|---|---|---|---|
| Follow up and iterate after launch | Check the shipped thing is used, iterate, stop what fails | 10/25 | PH-hb ("Make sure the things they've built are being used"), PO trait 8, LM (launch and keep launching) | incident.io: "the follow up conversation with the customer who asked for it" [read] |
| Instrument and measure impact | Define success metrics, add events, read the numbers | 7/25 (Alan, Anthropic, Intercom AI, n8n, Plain AI, Qonto, Railway) | PH-hb ("add some events"), PH-skills (tracking plan, funnels, retention, session replays), PH-small (usage, quality, revenue), MZ L3 ("Considers metrics"), SB | n8n: "Instrument features end-to-end so you can measure impact" [read] https://jobs.ashbyhq.com/n8n/896c58a8-0388-4037-b265-82b15633a568 |
| Use data to decide | Let usage data inform what to build or fix next | 5/25 (Alan, Anthropic, Attio, Intercom AI, n8n) | PO trait 2, DBX ("leverage customer insights/data"), PH-what. Counterweight: PH-skills says not "data-led per se" | Attio: "how to use data to ensure we're building the right thing" [read] |
| Experiments | Run controlled experiments, judge when one is worth it | 2/25 (Anthropic, Granola) | PH-what (A/B tests, feature flags), PH-skills ("How (and when) to run experiments"; not every change needs one) | Anthropic (nice to have): "Run experiments on activation, retention or learning outcomes" [read] |

### 7. Growth

| Competency | Short definition | Postings | Ladders | Example sources |
|---|---|---|---|---|
| Growth and conversion work | Funnels, self-serve signup, acquisition systems | 2/25 (Alan as main focus, Render as nice-to-have) | PH-skills (growth problems, activation, retention), PH-what (growth engineer is a distinct role) | Alan Growth posting [read] |
| Evangelise and launch | Promote what you built internally or externally, collect feedback | 2/25 (Plain AI, Qonto) | SVPG ("Evangelism Skills" for PMs), Intercom blog ("Being a brand ambassador") | Qonto: "Evangelise what you build" [read] |

### 8. Collaboration

| Competency | Short definition | Postings | Ladders | Example sources |
|---|---|---|---|---|
| Work with PM and design as a peer | Collaborate closely with product managers and designers, contribute beyond the spec | 16/25 | MZ L3 (help PMs and designers with non-functional requirements), MZ L5 (multi-disciplinary squads), PH-design, PH-small, LM (project owner leads discussion with designers, engineers, customer-facing staff), VC | Hex: "collaborating closely with designers, PMs, and AI engineers" [read] |
| Cross-functional with GTM, sales, support, security, legal | Work with non-product teams | 6/25 (Alan, Anthropic, Baseten, Causal, Harvey, n8n) | DBX (cross-functional stakeholders), PH-hb (customer success, support, marketing as demand signals) | Causal: iterate demos "alongside go-to-market" [read] https://jobs.ashbyhq.com/causal/2cb5da89-e32f-4132-9980-c06bc221f2b6 |
| Explain trade-offs and decisions | Communicate clearly to non-engineers and stakeholders, in writing | 6/25 (Anthropic, Ashby, Harvey, incident.io, OpenAI, Railway) | PO trait 4, MZ L4/L5, PH-skills (writing), PH hiring ("Good written communication is key") | incident.io: "explaining a tricky trade off to your team" [read] |
| Customer support duty | Take customer issues and support tickets | 2/25 (Ashby, lemlist) | PH-support (weekly Support Hero per team: fix bugs, decide whether requested features are worth building) | [read] https://posthog.com/handbook/engineering/operations/support-hero |

### 9. AI-specific (appears in the 2025 to 2026 postings)

| Competency | Short definition | Postings | Ladders | Example sources |
|---|---|---|---|---|
| Build LLM / agent product features | Ship features powered by models or agents | 12/25 | PH hiring ("built things agents actually use") | Linear AI: "Build AI-powered product features that feel native, fast, and delightful" [read] https://jobs.ashbyhq.com/linear/b4a7764e-c680-4bdf-9956-dc78f2ca94d5 |
| Prove AI output quality (evals) | Build evals, measure whether generated output serves the user | 8/25 (Anthropic, Granola bonus, Harvey, Hex, Intercom AI, Linear AI, Plain AI, Qonto) | none of the ladders read | Anthropic: show "how you knew the output was good" [read]; Plain AI: "knowing, conclusively, if they're making things better" [read] |
| AI-native way of working | Use AI coding tools daily and know their limits | 9/25 | PH-skills ("Coding with AI") | Harvey: "sharp instincts for where they accelerate work and where they fall short" [read] |
| AI product judgement | Know what makes a good AI product versus a gimmick | 2/25 (Linear AI, Plain AI) | none | Plain AI: "not as a gimmick" [read] |

### Frequent but outside the product/design scope (counted for context)

- Mentoring, code review, hiring: about 10/25 mention mentoring [read, keyword search]. Technical leadership, not product work.
- Stack, architecture, scalability: present in all 25; not coded, by brief.

### Ladder and reference codes (all [read] unless stated)

| Code | Source | URL |
|---|---|---|
| PH-hb | PostHog handbook, "How to do product, as an engineer" | https://posthog.com/handbook/engineering/product-engineering |
| PH-small | PostHog handbook, Small teams | https://posthog.com/handbook/company/small-teams |
| PH-what | PostHog, "What is a product engineer?" (read from the site's GitHub source; the live page came back truncated) | https://raw.githubusercontent.com/PostHog/posthog.com/master/contents/blog/what-is-a-product-engineer.md |
| PH-skills | PostHog, "Things product engineers need to know" (GitHub source; live page truncated) | https://raw.githubusercontent.com/PostHog/posthog.com/master/contents/product-engineer/skills.md |
| PH-design | PostHog handbook, Product Design for Engineers | https://posthog.com/handbook/engineering/product-design |
| PH-support | PostHog handbook, Support Hero | https://posthog.com/handbook/engineering/operations/support-hero |
| PH hiring | PostHog handbook, engineering hiring (does not name product engineers) | https://posthog.com/handbook/people/hiring-process/engineering-hiring |
| PO | Gergely Orosz, "The product-minded software engineer", 9 traits | https://blog.pragmaticengineer.com/the-product-minded-engineer/ |
| LM | Linear Method: index plus "Build with users", "Write issues not user stories", "Scope projects down" | https://linear.app/method |
| MZ | Monzo progression framework, web engineering (GitHub source; progression.monzo.com now redirects to monzo.com/careers) | https://raw.githubusercontent.com/monzo/progression-framework/master/frameworks/engineering/web.md |
| DBX | Dropbox engineering career framework, IC3 Software Engineer | https://dropbox.github.io/dbx-career-framework/ic3_software_engineer.html |
| SB | Supabase, "Who we hire at Supabase" | https://supabase.com/blog/who-we-hire |
| RS | Resend handbook, "How we ship new features" and "How to work with design team" | https://resend.com/handbook/engineering/how-we-ship-new-features.md |
| VC | Vercel, "Design Engineering at Vercel" (adjacent role, Design Engineer) | https://vercel.com/blog/design-engineering-at-vercel |
| IC | Intercom blog, "How product engineers can make an impact outside the code editor" (5 areas: brand ambassador, interviewing, onboarding, knowledge sharing, values; no product/design content) | https://www.intercom.com/blog/product-engineer-impact |
| SVPG | Cagan, Four big risks; Product model competencies; Coaching tools, the assessment | https://www.svpg.com/four-big-risks/ ; https://www.svpg.com/product-model-competencies/ ; https://www.svpg.com/coaching-tools-the-assessment/ |
| Lenny | Jules Walter in Lenny's Newsletter, "How to develop product sense" | https://www.lennysnewsletter.com/p/product-sense |

## Recognised product competency lists an engineer is expected to share

- **SVPG four risks** [read]: value and viability are the PM's, usability the designer's, feasibility the tech lead's ("accountable for the product's delivery"). The "Product model competencies" article says each competency "can contribute to all aspects of the solution", but it does not describe engineers doing discovery. https://www.svpg.com/product-model-competencies/
- **SVPG PM assessment** [read]: Knowledge (user and customer, data, industry and domain, business and company, product operational), Process (discovery, optimization, delivery techniques, product development process), People (team collaboration, stakeholder management, evangelism, leadership). https://www.svpg.com/coaching-tools-the-assessment/
- **Product sense, Jules Walter in Lenny's Newsletter** [read]: the skill of consistently crafting products with the intended impact on users; two parts, empathy and creativity; built by observing people using products, deconstructing everyday products, learning from great product thinkers, staying curious about technology changes. https://www.lennysnewsletter.com/p/product-sense
- **Reforge**: not read [not verified].
- How postings map to these lists [inferred]: postings ask the product engineer for the SVPG "user and customer knowledge" and "discovery" items (direct contact 12/25, problem shaping 12/25) and, at several companies, for the usability side (taste 11/25, design decisions 9/25). "Business and company knowledge" (3/25), "industry knowledge" (1/25), "stakeholder management" and "evangelism" (2/25) are rare. Viability risk is almost never asked of the engineer.

## Postings read (N = 25, 22 companies)

| # | Company | Title | Date (board) | URL |
|---|---|---|---|---|
| 1 | Alan | Product Engineer - Growth | 2026-11-24 | https://jobs.ashbyhq.com/alan/1b8c1b77-5259-4dfc-bb01-b7c970664bd6 |
| 2 | Anthropic | Senior Product Engineer, Education | 2026-08-13 | https://job-boards.greenhouse.io/anthropic/jobs/5389305008 |
| 3 | Ashby | Senior Product Engineer - Americas | 2026-04-30 | https://jobs.ashbyhq.com/Ashby/751768c6-8d97-4e91-a57d-6b85ce4b5a37 |
| 4 | Attio | Staff Product Engineer | 2026-08-19 | https://jobs.ashbyhq.com/attio/88050a69-b889-43e2-875b-fe8bfcdb8763 |
| 5 | Baseten | Product Platform - Product Engineer | 2026-10-22 | https://jobs.ashbyhq.com/baseten/7428d7cc-36d7-4d02-b19a-bd558fba6751 |
| 6 | Causal | Member of Technical Staff, Product Engineering | 2026-07-20 | https://jobs.ashbyhq.com/causal/2cb5da89-e32f-4132-9980-c06bc221f2b6 |
| 7 | Granola | Product Engineer (Full Stack) | 2026-10-16 | https://jobs.ashbyhq.com/granola/beb98f7b-a6c8-4949-a0c1-1ac963dfa449 |
| 8 | Harvey | Staff/Sr. Staff Software Engineer, Product Engineering | 2026-09-09 | https://jobs.ashbyhq.com/harvey/2efd8803-3b24-4271-9c86-98a8b35be9ed |
| 9 | Hex | Product Engineer Intern | 2026-09-09 | https://jobs.ashbyhq.com/hex/45022740-b0ca-4a54-a98b-b90f9b4a9a30 |
| 10 | incident.io | Product Engineer | 2026-08-14 | https://jobs.ashbyhq.com/incident/b4edacb2-1008-476f-9b96-d5c9f39b81a9 |
| 11 | Intercom (Fin) | Product Engineer | 2025-11-02 | https://job-boards.greenhouse.io/intercom/jobs/7371989 |
| 12 | Intercom (Fin) | Staff Product Engineer, AI | 2025-11-13 | https://job-boards.greenhouse.io/intercom/jobs/7393922 |
| 13 | Legora | Software Engineer - Product Engineering | 2026-05-22 | https://jobs.ashbyhq.com/legora/3ecb346f-1903-4d06-99ca-e28ef3806bbb |
| 14 | lemlist | Senior Fullstack TypeScript Developer (Product Engineer) | 2026-10-26 | https://jobs.ashbyhq.com/lemlist/c72e127d-1d9e-47e7-9013-81068949bd6c |
| 15 | Linear | Product Engineer | 2026-06-09 | https://jobs.ashbyhq.com/linear/0c7c2e26-0a98-42cf-a47c-9a3999fb513b |
| 16 | Linear | Senior / Staff Product Engineer, Applied AI | 2025-07-10 | https://jobs.ashbyhq.com/linear/b4a7764e-c680-4bdf-9956-dc78f2ca94d5 |
| 17 | n8n | Senior Product Engineer (TS/NodeJS/Vue) | 2026-03-04 | https://jobs.ashbyhq.com/n8n/896c58a8-0388-4037-b265-82b15633a568 |
| 18 | OpenAI | Product Engineer, Cyber | 2026-09-02 | https://jobs.ashbyhq.com/openai/c442eab0-b8b4-40f6-b0f2-0fc91aea294a |
| 19 | Plain | Product Engineer (Full Stack) | 2026-04-17 | https://jobs.ashbyhq.com/plain/11251278-77a8-475a-afa6-aa62e0a2a1df |
| 20 | Plain | Senior Product Engineer (AI) | 2025-11-10 | https://jobs.ashbyhq.com/plain/fd10161b-2139-4432-ab75-59be1a12da23 |
| 21 | Polar | Product Engineering | 2026-10-08 | https://jobs.ashbyhq.com/polar/d2f09190-24ec-444f-8642-98596af4a793 |
| 22 | Qonto | Staff Product Engineer - AI Core | 2026-11-26 | https://jobs.ashbyhq.com/qonto/b822acb0-0283-408b-9d45-6ea6e4a2d666 |
| 23 | Railway | Senior Product Engineer, Scalability | 2026-06-11 | https://jobs.ashbyhq.com/Railway/5f51771e-339f-49f9-8da2-e3c7179c7bad |
| 24 | Render | Postgres Product Engineer | 2026-07-16 | https://jobs.ashbyhq.com/render/f4883b3d-ada1-4859-931b-61881f7f9c00 |
| 25 | Watershed | Senior product engineer | 2026-08-30 | https://jobs.ashbyhq.com/Watershed/a0085e3d-f7b1-4aae-93b7-3a8792c4aba9 |

The title "Product Engineer" covers very different jobs [inferred]: some postings carry almost no product content (lemlist, Legora, Railway, Render, Watershed are mostly technical, Watershed is UI/UX specialist); others are near-PM roles (Ashby, Qonto, Granola, incident.io).

## What is NOT part of the role, according to the sources

| Excluded | Source | Tag |
|---|---|---|
| Company strategy and upstream customer research, at Ashby: "Product Managers (and Designers) build strategy, do customer research, and hand off problem briefs to Engineers" | https://jobs.ashbyhq.com/Ashby/751768c6-8d97-4e91-a57d-6b85ce4b5a37 | [read] |
| Value and viability risk in the SVPG model (owned by the PM); usability risk owned by the designer | https://www.svpg.com/four-big-risks/ | [read] |
| Being a "genius designer"; designers come in late for polish or hard problems; the engineer should ship without a designer for v0.1/MVP and copy existing patterns | PH-skills, PH-design | [read] |
| Being "data-led per se", an MBA, or an experiment for every change | PH-skills | [read] |
| Treating briefs, mockups, reports or presentations as the goal | PH-what | [read] |
| User stories as a format (Linear calls them "a cargo cult ritual") | https://linear.app/method/write-issues-not-user-stories | [read] |
| Project management, sprint planning, "company-driven process" (Ashby lists these as reasons not to apply) | Ashby posting | [read] |
| People management (Plain: "firmly looking for ... an individual contributor") | Plain postings | [read] |
| Brand, marketing and visual craft (shaders, 3D, video, brand pages): this is the Design Engineer role, a separate title on the same boards (Ashby, Granola, Notion, tldraw, Warp, Pylon, Lovable, Legora, Campfire, Perplexity, Rillet, Palantir, Baseten) | VC; board listings | [read] for VC; board titles [read], their texts not read |
| Named prioritisation frameworks, personas, JTBD, formal usability-test protocols, hypotheses docs, appetite: never mentioned in the 25 postings | keyword search plus full reading | [read]; whether they are excluded or simply implicit is [inferred] |
| Growth across products (signup and revenue across the company): a "growth engineer" per PostHog, distinct from the product engineer | PH-what | [read] |

## Failures and limits

- **CircleCI engineering competency matrix**: not read. The matrix is a spreadsheet; the CircleCI blog gives only category shares (about 20% technical, same share for feedback/communication/collaboration). progression.fyi/f/circle-ci now redirects to an unrelated site; engleader.dev returned only a title. https://circleci.com/blog/why-we-re-designed-our-engineering-career-paths-at-circleci/ [read, matrix itself not verified].
- **Monzo**: progression.monzo.com redirects to monzo.com/careers; read the GitHub source instead.
- **Ramp**: no Ramp-written definition of product engineer found; Ashby board had 183 jobs, none titled Product Engineer [read]. The dbt blog's "PEDD" description is secondhand [not verified].
- **Vercel**: no Product Engineer posting (85 jobs on Greenhouse, 0 matching) [read]; only the Design Engineer blog was used.
- **Supabase, Resend**: no Product Engineer posting on their boards at the date of the pull [read].
- **PostHog** live pages "What is a product engineer?" and "Things product engineers need to know" came back truncated; read via GitHub source. PostHog's board had no open Product Engineer role, only "Product Manager, Observability (ex-founder or ex-product engineer)" (title only) [read].
- **Welcome to the Jungle, YC Work at a Startup**: not read.
- **Reforge**: not read.
- Coding is one person's single pass [inferred]; borderline calls are noted in the tables.
