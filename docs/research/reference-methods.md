# B. Reference methods for the product side of a product engineer

Digest compiled 2026-11-28 to check and improve a lean, step-by-step product framework (7 skills:
product-method router, problem-brief, prioritization with RICE questions and appetite, shape-solution
with three options and Cagan's four risks, user-test-protocol 10 min / 3 people / think-aloud,
metrics-plan with one value number and guardrails, ship-and-learn).

## How to read the tags

- **[read]**: I fetched the primary page (author's site, official book site, the free online book, the
  author's own paper) and the claim comes from it. Most pages were read through a fetch tool that
  returns an extraction, not raw HTML, so short quoted phrases may be lightly normalised. Three PDFs
  were converted to raw text with Ghostscript and quoted verbatim: Kohavi & Longbotham's encyclopedia
  entry, Chapter 1 of *Trustworthy Online Controlled Experiments* (official free chapter), and the
  HEART paper (Google's author version). Those are marked **[read, verbatim]**.
- **[secondary]**: from a summary, review, podcast recap or third-party guide, not from the author.
- **[not verified]**: seen only in a search-result summary, or recalled, and not confirmed on a page I
  opened. Treat as a lead, not a fact.
- **[inferred]**: my own deduction from the sources (for example a "when not to use" line). Not a claim
  the author makes.

No page numbers are given unless a source showed them. No book PDFs or buyer copies were downloaded.
Paywalled items (HBR article by Christensen, the books themselves) are flagged where they block a claim.

---

## 1. Teresa Torres, Continuous Discovery Habits (producttalk.org)

### Steps in order

1. **Set one outcome** for the team. [read] https://www.producttalk.org/opportunity-solution-trees/
   - Three kinds: business outcome (health of the business, usually financial, lagging), product
     outcome (customer behaviour or sentiment in the product, should lead the business outcome),
     traction metric (adoption of one feature). [read] https://www.producttalk.org/shifting-from-outputs-to-outcomes/
   - Default top of the tree is a **product outcome**. Business outcomes are hard for a team to move
     directly; traction metrics are too narrow for discovery. [read] OST article.
   - The outcome comes from a two-way negotiation: leader brings the business view, trio brings
     customer and technology knowledge. Start with a *learning* outcome on a new metric, move to a
     *performance* outcome once you know what moves it. One outcome at a time, ideally kept two to
     three quarters. [read] outputs-to-outcomes article.
   - A new tree when the *direction* changes, not when the target number changes. [read] OST article.
2. **Interview weekly, story-based.** Open with "Tell me about the last time you..." and ask for one
   specific past episode, never what people usually do or would do. A first answer like "last night
   after dinner" is not a story yet: the interviewer helps the participant recall the full sequence.
   At least one interview a week; automate recruiting so one is always on the calendar (recruit in
   product, through customer-facing teams, or an advisory board). The trio interviews together: one
   leads, two watch and synthesise. Usability tests, sales calls and support calls are not customer
   interviews. [read] https://www.producttalk.org/customer-interviews/
3. **Interview snapshot right after each interview.** Sections: name, photo, quick facts (for later
   segmentation), memorable quote, opportunities, insights (notable but not yet actionable),
   experience map of the story's key moments. Suggested slot: 20 to 30 min interview then 15 to 25
   min snapshot, while the story is fresh. [read] https://www.producttalk.org/interview-snapshot/
4. **Experience map.** Each trio member draws the current customer experience alone, then they merge
   into one shared map; drawing beats words because words hide disagreement. The comprehensive map is
   an amalgamation of the individual snapshot maps. [not verified: search summary of the snapshot page]
   plus [secondary] https://evansamek.substack.com/p/summary-continuous-discovery-habits and
   https://maze.co/blog/making-better-product-decisions-with-teresa-torres/
5. **Opportunity space.** Opportunities are unmet needs, pain points, desires heard in stories, not
   invented and not solutions. Structure: top-level moments from the experience map, then parent and
   child opportunities; a child is a subset of its parent; siblings are distinct so each can be
   addressed alone. Solution-in-disguise test: is there more than one way to address it? If not, ask
   why until there is. [read] OST article; https://www.producttalk.org/opportunity-mapping/
6. **Pick one target opportunity** once you have a rough draft (about three to four interviews),
   comparing opportunities on sizing, market, company and customer factors. **Do not assess effort
   here.** [read] OST article.
7. **Generate many solutions for that one opportunity only**, narrow to a consideration set and keep
   **at least three** to compare (3 to 5 in the compare-and-contrast article, chosen with dot voting).
   The question is "which looks best?" not "is this good?". [read] OST article;
   https://www.producttalk.org/compare-and-contrast-decisions/
8. **Surface assumptions** for each of the (three) solutions: story map the solution, walk the lines of
   the tree (each link is an inference), define the ideal customer profile, audit data practices,
   pre-mortem. Phrase each so it must be true for the idea to work. [read]
   https://www.producttalk.org/assumption-testing/
   - Five types: desirability, viability, feasibility, usability, ethical. Don't debate which bucket an
     assumption belongs to; enumerating by type is only a generation aid. Desirability maps to Cagan's
     value risk; ethical is her addition. [read] https://www.producttalk.org/five-types-of-assumptions/
   - Start with desirability; teams are biased toward usability assumptions. [not verified: search
     summary of producttalk pages]
9. **Assumption mapping**: plot importance against existing evidence; riskiest = important with weak
   evidence. The 2x2 is David Bland's (*Testing Business Ideas*). [read] assumption-testing article;
   Bland attribution [not verified: search summary].
10. **Assumption tests**: prototype tests that simulate a specific moment, one-question surveys about
    past behaviour, data mining, research spikes. **Define success criteria before running.** Track
    assumption, audience, test, criteria, result, action. Compare across the solutions and decide
    across several tests, never one. [read] assumption-testing article.

### Artifacts
Outcome statement; interview snapshots (one per interview); experience map; opportunity solution tree;
story map per solution; assumption map; assumption-test log with pre-set success criteria. [read]

### Rules most often gotten wrong
- Opportunities written as solutions ("we need a dashboard"). [read] OST article.
- Brainstorming across the whole tree instead of one target opportunity. [read]
- Testing whole ideas instead of individual assumptions; no success criteria up front; deciding from a
  single test. [read] assumption-testing article.
- Asking generalised or future questions ("how do you usually..."). [read] customer-interviews.
- Using a traction metric or an untouchable business metric as the outcome; several outcomes at once.
  [read] outputs-to-outcomes; OST article.
- Over-reacting to the latest interview or support ticket. [read] OST article.
- Judging opportunities by effort. [read] OST article.

### When not to use [inferred]
- No reachable customers each week (regulated buyers, pre-launch hardware): the weekly cadence breaks;
  batch interviews instead.
- A team without a negotiable outcome (pure delivery of a mandated feature): build a smaller tree
  around the mandated feature's assumptions only.
- A one-person team: the trio roles collapse; keep snapshot, OST and assumption tests, drop the
  "three people interview" rule.

---

## 2. Marty Cagan, Inspired / Empowered / Transformed (svpg.com)

### The four risks [read] https://www.svpg.com/four-big-risks/
| Risk | Question | Owner |
|---|---|---|
| Value | will customers buy it or users choose to use it | Product manager |
| Usability | can users figure out how to use it | Product designer |
| Feasibility | can engineers build it with the time, skills and technology available | Lead engineer |
| Business viability | does it work for the various parts of the business | Product manager |
- Tackle big risks early, especially value and business risk. Value is usually the hardest; viability
  is the one PMs most under-estimate or avoid. [read]
- Discovery principles from *Inspired* ch. 33: validate ideas on real users and customers; fastest,
  cheapest way possible; validate feasibility and viability during discovery, not after. [secondary]
  https://grahammann.net/book-notes/inspired-marty-cagan ; book chapter number [not verified].

### Prototype types [read] https://www.svpg.com/flavors-of-prototypes/
1. **Feasibility prototype**: engineers write just enough code to answer a technical question
   (new tech, algorithm, performance).
2. **Low-fidelity user prototype**: interactive wireframe; information and workflow only; no visual
   design, no real data.
3. **High-fidelity user prototype**: looks real, simulated data. Good for usability and for learning
   *why* users reject a concept. Cagan: it proves nothing; positive feedback from 10 to 15 users is not
   proof of value; you cannot test relevance with fake data.
4. **Live-data prototype**: real data, real traffic, only critical use cases, no productisation (no
   full edge cases, test automation, SEO, localisation, scale). Tested via A/B, opt-in or invite. A
   couple of days to a couple of weeks. It is not a product: if it works, engineers productise it.
5. **Hybrid**: mixes, for example live data without live traffic to observe relevance qualitatively.
- Rule: choose the fastest, cheapest prototype that fits the risk. [read]
- Wizard of Oz is not named in this article. [read: absence] Concierge appears in *Inspired*'s ideation
  techniques per the book's table of contents [secondary].

### Opportunity assessment
- Old SVPG version, 10 questions in order: problem (value proposition), for whom (target market), how
  big (market size), alternatives (competition), why us (differentiator), why now (market window), how
  to get to market (go-to-market), how to measure success / make money, critical success factors
  (solution requirements), go / no-go recommendation. Quick and light, an alternative to the MRD.
  [read] https://www.svpg.com/assessing-product-opportunities/
- *Inspired* 2nd edition reduces it to four: business objective, key results, customer problem, target
  market. [secondary] https://maa1.medium.com/book-review-inspired-how-to-create-tech-products-customers-love-4fc8e8f26739
  and https://www.productbookshelf.com/2021/01/product-discovery-techniques/ ; [not verified] on svpg.com.
- Use the opportunity assessment for typical discovery; use the **customer letter** (Amazon
  press-release variant) for larger efforts with several problems or objectives. [not verified: search
  summary of https://www.svpg.com/the-customer-letter/]
- Lean Canvas for a new company or product line; opportunity assessment for an existing product.
  [not verified: search summary of https://www.svpg.com/lean-canvas-vs-opportunity-assessment/]

### Product strategy [read] https://www.svpg.com/product-strategy-overview/
Vision is the destination; strategy has four parts: **focus** (choose the few things; a team over 100%
committed or tracking ~50 objectives has no focus), **insights** (from data, customers, technology,
industry; the hardest part), **action** (give teams objectives and strategic context, not roadmaps),
**management** (track, remove obstacles, no micromanagement).

### Discovery techniques (map of *Inspired* 2nd ed.) [secondary: table of contents via booktopia and summaries]
Framing (opportunity assessment, customer letter, startup canvas); planning (story map, customer
discovery programme with six reference customers); ideation (customer interviews, concierge, customer
misbehaviour, hack days); prototyping (feasibility, user, live-data, hybrid); testing (usability, value
via demand / qualitative / quantitative, feasibility, viability).

### Rules most often gotten wrong
- Treating a positive reaction to a high-fidelity prototype as value proof. [read] flavors article.
- Skipping viability (legal, sales, finance, support) until after build. [read] four-risks.
- Shipping a live-data prototype as the product. [read] flavors article.
- Assigning risks to the wrong owner (engineer only checked at the end). [read] four-risks.

### When not to use [inferred]
- Opportunity assessment's market-size and go-to-market questions are overkill for an internal fix or
  a small iteration: answer only problem, for whom, success measure.
- Live-data prototypes need traffic; at a few dozen users a user prototype plus observation is cheaper.

---

## 3. The Mom Test (Rob Fitzpatrick)

**Source warning.** The official site (momtestbook.com) states no rules; it sells the book and points
teachers to chapters: ch. 1 (good vs bad questions, pp. 11 to 26), ch. 2 (three causes of bad data,
pp. 27 to 46), ch. 3 (important questions, "big 3" learning goals), ch. 5 (commitment and advancement,
pp. 73 to 84), with four exercises (good/bad question, risk analysis and big 3, plan commitments, mock
conversations). [read] https://www.momtestbook.com/ and https://www.momtestbook.com/teachers
Author videos exist (mini-workshop on gaps in customer understanding, "Impatience is killing your
customer learning", Q&A on mixing learning and hard commitment in one meeting) but I did not read
transcripts. [read: listing only] http://robfitz.com/
Everything below comes from secondary summaries and should be checked against the book.

### Rules [secondary]
1. Talk about their life instead of your idea.
2. Ask about specifics in the past instead of generics or opinions about the future.
3. Talk less and listen more.
(Wording as quoted on Goodreads, attributed to p. 12 [not verified page].)
https://www.goodreads.com/book/show/52283963 ; https://www.lesswrong.com/posts/fuktKYSvzFMTfPpeT/the-mom-test-summary-and-thoughts

### Bad data and how to fix it [secondary]
- **Compliments**: deflect, return to their current workflow.
- **Fluff**: generic ("I usually"), future ("I would"), hypothetical ("I might"). Anchor to a specific
  past instance ("when did that last happen?").
- **Ideas / feature requests**: note them, dig for the motivation underneath.
https://www.supersummary.com/the-mom-test/summary/ ; https://www.lesswrong.com/posts/fuktKYSvzFMTfPpeT/the-mom-test-summary-and-thoughts

### Good vs bad questions [secondary]
Bad: "Would you buy...?", "How much would you pay?", "Do you think it's a good idea?". Good: "What did
you do the last time this problem came up?", "What have you tried?", "How are you dealing with it now?",
"What does it cost you?". https://www.scribd.com/document/673781285/The-Mom-Test summary text (not the book)

### Commitment and advancement [secondary]
- Commitment = they give up something of value: **time, reputation, money**. Advancement = the
  relationship moves to a concrete next step in the buying or using process.
- A meeting with no commitment ("great, keep me posted") failed even if it felt good. Leads who keep
  being nice without committing are "zombie leads".
https://dev.to/egepakten/the-mom-test-chapter-5-commitment-and-advancement-1k27 ; LessWrong summary.

### Running and recording [secondary / not verified]
Prepare the big 3 questions you must learn; keep it casual rather than a formal "interview"; take notes
with symbols for emotions, pains, goals, obstacles, workarounds, money; review notes with the team.
[not verified: from memory of summaries; no primary page read]

### Rules most often gotten wrong [secondary]
- Pitching the idea mid-conversation, which turns data into compliments.
- Accepting future-tense promises as validation.
- Leaving with no commitment and calling it a good meeting.

### When not to use [inferred]
- Usability questions (can they use this screen?): use a task-based test, not a conversation.
- Large-sample questions (how many users want X): it is qualitative by design.

---

## 4. Jobs to be Done: three camps

### 4a. Christensen (progress in a circumstance)
- Job = the progress a person is trying to make in a particular circumstance; people "hire" products
  when a job arises; every job has functional, social and emotional dimensions; jobs shift with
  circumstances; learn from people who already bought, through detailed stories. [read]
  https://www.christenseninstitute.org/theory/jobs-to-be-done/
- HBR "Know Your Customers' Jobs to Be Done" (Sept 2016) is paywalled; I only saw the teaser.
  [read: paywall] https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- Milkshake: morning commuters hire it as a long, filling, one-handed breakfast for a boring drive;
  afternoon parents hire it as a treat. [secondary] multiple summaries; restaurant chain name
  [not verified].

### 4b. Moesta / Spiek, switch interview (jobstobedone.org)
- **Who**: people who recently bought, used or switched to or from the product within your competitor
  set. Not a satisfaction survey. [read] https://jobstobedone.org/radio/unpacking-the-progress-making-forces-diagram/
- **Timeline**: first thought, passive looking, (event), active looking, (event), deciding, first use
  / consuming. Reconstruct it, "dance up and down" the timeline and fill gaps ("tell me about this
  year gap"). Stage list is the site's editorial summary. [read]
- **Forces of progress**: push of the current situation, pull of the new solution, anxiety of the
  new, habit of the present. Push and pull drive change; anxiety and habit resist; forces accumulate
  until they tip; strong habit can block even favourable forces. Sketch the forces right after the
  interview. Do not ask about anxiety directly (blank stares): get it from the story. Struggling
  moments are the seed of innovation and are mostly emotional or social. [read]
- Same action (requesting a demo) means different things at different timeline stages. [secondary]
  https://saasclub.io/podcast/jobs-to-be-done-bob-moesta-423/

### 4c. Ulwick, Outcome-Driven Innovation (strategyn.com)
- **Job statement**: verb + object + optional contextual clarifier, no adjectives. [read]
  https://strategyn.com/jobs-to-be-done-template/
- **Universal job map**: define, locate, prepare, confirm, execute, monitor, modify, conclude. It is a
  needs view (what they try to get done), not a process map of what they do. [read] template page;
  "needs view" phrasing [not verified: search summary]; introduced in HBR 2008 by Bettencourt & Ulwick
  [not verified].
- **Desired outcome statement**: direction of improvement + metric + object of control + optional
  contextual clarifier, e.g. "Minimize the time it takes to identify the correct drill bit size for
  the material being drilled". Solution-agnostic, measurable, survey-testable; typically 50 to 150
  outcomes per job. [read] template page.
- **Opportunity score** = importance + max(importance − satisfaction, 0), both rated on a 10-point
  scale in a survey; high importance and low satisfaction = under-served. [read] template page.
- Also related jobs, emotional jobs, consumption jobs (setup, maintenance, disposal). [read]

### Where they disagree
- Klement labelled ODI "jobs-as-activities" and Christensen/Moesta "jobs-as-progress" (Jan 2018).
  Ulwick rejects the label, says ODI is not activity-focused and that Christensen would disagree with
  Klement. [not verified: search summary of https://jobs-to-be-done.com/alan-klements-war-on-jobs-to-be-done-dad8eaed567c]
- Strategyn criticises story templates ("When I..., I want to..., so I can...") as not quantified and
  not fundable. [read] template page.
- Method gap [inferred from read sources]: Moesta works from ~10 to 20 switch stories and causal
  forces; Ulwick needs outcome statements rated by a survey sample large enough to rank 50 to 150
  outcomes. Sample sizes "10 to 20 vs 200 to 500+" [not verified].
- Unit of analysis: Christensen/Moesta, the circumstance and the switch (why now); Ulwick, the stable
  job and its measurable outcomes (what "better" means). [read] across the three sources.

### Rules most often gotten wrong
- Interviewing people who have not switched (or prospects) instead of recent switchers. [read] Moesta.
- Asking "why did you buy?" directly; Christensen Institute says the job is not just the reason. [read]
- Writing outcome statements that name a solution or use vague adjectives. [read] Strategyn.
- Ignoring anxiety and habit, then wondering why a better product does not convert. [read] Moesta.

### When not to use [inferred]
- ODI survey with fewer than about a hundred reachable customers: the ranking is noise; keep only the
  job map and outcome format as a writing aid.
- Switch interviews for a product nobody has switched to yet: interview switchers into the closest
  current alternative instead.

---

## 5. Shape Up (Basecamp, free book at basecamp.com/shapeup)

### Shaping, four steps [read] https://basecamp.com/shapeup/1.1-chapter-02
1. **Set boundaries** (appetite + narrowed problem).
2. **Rough out the elements** (breadboard, fat-marker sketch).
3. **Address risks and rabbit holes.**
4. **Write the pitch.**
Shaped work is **rough** (room left for designers and programmers), **solved** (main elements connect,
known holes removed), **bounded** (appetite and no-gos). Wireframes are too concrete, words too
abstract. Shaping is private until a bet is made; the shaper must be technical enough to judge what is
hard. [read]

### Appetite [read] https://basecamp.com/shapeup/1.2-chapter-03
- Appetite is a time budget, **not an estimate**: start with a number, end with a design. Small batch:
  one designer plus one or two programmers for one to two weeks; big batch: same team six weeks.
- Fixed time, variable scope. "Good" is relative to the constraint.
- Default answer to a raw idea: "Interesting. Maybe some day." (no backlog entry).
- Narrow the problem: ask what is really going wrong, find the **baseline** (what customers do today).
- Grab-bags ("redesign Files", "2.0") are not projects; split into problems with their own appetite.

### Elements [read] https://basecamp.com/shapeup/1.3-chapter-04
- **Breadboard**: places (screens, dialogs, menus), affordances (buttons, fields, copy), connection
  lines. Words, not pictures.
- **Fat-marker sketch**: so thick that detail is impossible; only for visual problems.
- Work alone or with one trusted partner; output is a short list of concrete elements, not a spec.

### Risks and rabbit holes [read] https://basecamp.com/shapeup/1.4-chapter-05
- Aim for a thin-tailed project (might overrun a week, not several times the appetite).
- Walk the use case slowly; ask: new technical work never done? assumptions on how parts fit? an
  assumed design solution nobody found? a hard decision to settle now?
- **Patch** holes with a simpler decided solution; **declare out of bounds**; **cut back** nice-to-haves.
- Present to technical experts as "is X possible in six weeks?", not "is X possible?". Hunt for time
  bombs.

### Pitch, five ingredients [read] https://basecamp.com/shapeup/1.5-chapter-06
Problem (ideally one specific story, sets the baseline), appetite, solution (elements, embedded or
annotated fat-marker sketches), rabbit holes, no-gos. Always a problem with a solution. Posted async;
comments add holes; yes/no happens at the betting table.

### Betting [read] https://basecamp.com/shapeup/2.1-chapter-07 ; https://basecamp.com/shapeup/2.2-chapter-08 ; https://basecamp.com/shapeup/2.3-chapter-09
- **No central backlog**; a few pitches per cycle; unchosen ones are dropped; important ideas come
  back.
- Six-week cycles, two-week cool-down; betting table in cool-down.
- **Circuit breaker**: no extension by default if the bet does not ship.
- Bugs are not automatically priority; cool-down or a pitch.
- Betting questions: does the problem matter? is the appetite right? is the solution attractive? is
  this the right time? are the right people available?
- New products: R&D mode (spike, not ship), production mode, cleanup mode (max two cycles).

### Building: hill charts and scope hammering [read] https://basecamp.com/shapeup/3.4-chapter-13 ; https://basecamp.com/shapeup/3.5-chapter-14
- Hill chart: uphill = figuring out, downhill = executing; dots = scopes. A stuck dot is a raised hand.
  Build your way uphill (thinking is not enough); push the scariest scopes over the top first.
- Compare to the **baseline, not the ideal**. Scope grows like grass; the team cuts it.
- Scope hammering questions: must-have? ship without it? what if we don't? new or pre-existing
  problem? how likely? core or edge? real impact? aligned with the audience? Nice-to-haves marked "~".
- QA is a level-up, not a gate. Extend rarely, by a couple of weeks, only if remaining work is
  must-have and all downhill; uphill work at the end means it goes back to shaping.

### Rules most often gotten wrong
- Treating appetite as an estimate. [read]
- Pitching a problem without a solution, or a wireframe-level spec. [read]
- Keeping a backlog "just in case". [read]
- Extending a late project by default instead of re-shaping. [read]
- Comparing the result to the ideal instead of the baseline. [read]

### When not to use [inferred]
- Six-week cycles and betting tables assume several teams and a steady product; a solo engineer keeps
  appetite, breadboard, rabbit holes, no-gos, pitch and scope hammering, and drops cycles, cool-down
  and the betting meeting (or makes it a 15-minute self-review).
- Pure unknown problem (no idea what the problem is): shaping assumes a narrowed problem; do discovery
  first.

---

## 6. GV Design Sprint (Jake Knapp)

### The five days [read] https://www.character.vc/guide/design-sprint (thesprintbook.com redirects to character.vc/sprint) ; https://www.gv.com/sprint/
- **Monday, map**: long-term goal; risks turned into sprint questions; customer map of 5 to 15 steps;
  expert interviews with How-Might-We notes; vote; pick a target.
- **Tuesday, sketch**: lightning demos; divide or swarm; four-step sketch (notes, ideas, Crazy 8s,
  three-panel solution sketch); start recruiting customers.
- **Wednesday, decide**: sticky decision (art museum, heat map, speed critique, straw poll, Decider's
  supervote); winners vs maybe-laters; rumble or all-in-one; storyboard of about fifteen frames.
- **Thursday, prototype**: "fake it"; roles maker, stitcher, writer, asset collector, interviewer;
  trial run; interview script.
- **Friday, test**: five customer interviews in one day ("five is the magic number"), observation
  grid, Decider decides next steps.
- Roles: **Decider** (without one, decisions don't stick) and **Facilitator**; team of seven or fewer.
- Norms: timebox; breaks every 60 to 90 min; shut down messaging; "work alone together" (group
  brainstorms don't work).
- When: high stakes, not enough time, or just plain stuck. [read] guide page; same three situations
  in the book excerpt [not verified: search summary of the Simon & Schuster excerpt, page returned 403].
- The guide says a solo sprint "isn't as good" as a team one, and recommends a Foundation Sprint before
  a first Design Sprint; five days needed especially the first time. [read]

### What to keep for a solo engineer [inferred]
Keep: write the long-term goal and the sprint questions (= riskiest assumptions); a 5 to 15 step map;
lightning demos (look at three existing products); sketch alone, three-panel; storyboard before
building; a "fake it" prototype in a day; **five interviews back to back on one day** with an
observation grid. Drop: Decider/Facilitator roles, voting rituals, expert interviews unless an expert
exists, the full week.

### Rules most often gotten wrong
- No real Decider, so Friday's results change nothing. [read]
- Group brainstorming instead of individual sketching. [read]
- Building production code on Thursday instead of a façade. [read: "fake it"]

### When not to use [inferred]
Small, well-understood iterations; problems where a week of five people costs more than shipping and
measuring; products without five reachable target customers in one week.

---

## 7. Experimentation: Kohavi, Tang, Xu, *Trustworthy Online Controlled Experiments*

Primary sources read: official free Chapter 1 PDF from https://experimentguide.com/ [read, verbatim];
Kohavi & Longbotham, encyclopedia entry "Online Controlled Experiments and A/B Tests", 2023 author
version https://exp-platform.com/Documents/2023-03-11EncyclopeiaMLDSABTestingFinal.pdf [read, verbatim].

### Steps (as a practitioner checklist assembled from those two sources) [read, verbatim, ordering inferred]
1. **Check the ingredients**: units that can be randomised without interference; enough units ("we
   recommend thousands of experimental units"); agreed key metrics, ideally an OEC; changes easy to
   make. Small startups can start "initially looking for big effects". [ch. 1]
2. **Define the OEC**: a quantitative measure of the experiment's objective, measurable in the short
   term (the experiment's duration) yet believed to causally drive long-term objectives. Profit and
   market share are bad OECs (short-term theatrics); sessions per user is a better OEC for search;
   think about drivers of lifetime value. [ch. 1; encyclopedia]
3. **Define guardrails**: two kinds. *Organisational* guardrails protect the business (what you are
   not willing to harm, e.g. latency, user metrics); *trust-related* guardrails detect broken
   experiments (SRM, telemetry loss, cache hit rate, cookie write rate). Ch. 1 shows guardrails as
   equivalent to giving a metric a high weight in the OEC. [read: ch. 1 bullets; Cambridge chapter
   abstract via search [not verified]; encyclopedia checklist item 10 [read, verbatim]]
4. **Size for power**: e.g. 80% chance of significance if the effect is X%. Rule of thumb per variant
   n ≈ 16σ²/Δ² (95% confidence, 80% power), from Kohavi et al. 2009 citing van Belle. [not verified:
   search summary of https://ai.stanford.edu/~ronnyk/2009controlledExperimentsOnTheWebSurvey.pdf]
   Power differs by metric: 100,000 users for two weeks may detect 1% on one metric and only 3% on
   another. [encyclopedia, verbatim]
5. **Run at least one full week**, then more weeks; longer if novelty or primacy effects are suspected.
   [encyclopedia, verbatim]
6. **Increase sensitivity** when traffic is short: more units, 50/50 split, more sensitive metric
   (conversion rate beats revenue per user; split revenue into conversion and revenue per purchaser),
   outlier removal or capping, log transform, analyse only triggered users, CUPED with pre-experiment
   data. [encyclopedia, verbatim]
7. **Check trust before reading results**: single-variant exposure; enough power; **SRM**: compare
   planned vs actual split, hide scorecards if the p-value of the ratio is very low (e.g. < 0.001);
   triggered analysis; multiple-testing corrections; **peeking at intermediate results requires
   corrections** (Johari et al. 2017); performance differences; interactions; SUTVA; heterogeneous
   effects; guardrails; survivorship bias; bots. [encyclopedia, verbatim]
8. **Apply Twyman's law**: any figure that looks interesting or different is usually wrong;
   double-check breakthrough positive results. [ch. 1, verbatim]
9. **Expect most ideas to fail**: about one third of ideas tested at Microsoft improved their target
   metric. [encyclopedia, verbatim]
- SRM paper: Fabijan et al., KDD 2019 (Kohavi is not an author; he promotes it). Chi-square test.
  [not verified: search summary of https://exp-platform.com/Documents/2019_KDDFabijanGupchupFuptaOmhoverVermeerDmitriev.pdf]

### What to do at low traffic
- Ch. 1: "thousands" of units for useful experiments; small startups look for big effects first. [read, verbatim]
- Encyclopedia: even small sites can detect moderate or large changes. [read, verbatim]
- Kohavi on Lenny's podcast: start at tens of thousands of users; around 200,000 users for ~5% effects;
  below that, build the culture and the platform. [secondary: transcript recap
  https://kylifornication-code.github.io/lennys-podcast-recapper/episode/ronny-kohavi/ , exact wording not verified]
- Shipping without a controlled test is itself "an inefficient sequential test where one looks at the
  time series" and rolls back if key metrics fall. [encyclopedia, verbatim]
- [inferred] Below thousands of users: no A/B test; ship behind a flag, compare before/after on the
  value number with the guardrails watched, and get the causal "why" from qualitative tests (section 9).
  Report it as a non-causal observation.

### Rules most often gotten wrong
- Picking revenue or a lagging business metric as the OEC. [read]
- Not checking SRM (Kohavi: system not trustworthy without it). [not verified: tweet via search]
- Peeking and stopping on the first significant result without sequential correction. [read]
- Running under-powered tests and celebrating noise (Twyman). [read]
- Running less than a full weekly cycle. [read]

### When not to use [read + inferred]
Units interfere (marketplaces, social, collaboration tools violate SUTVA) [read]; too few units [read];
changes hard to make or not reversible [read]; ethics: would it be a PR problem if published? [read]

---

## 8. Picking metrics: Lean Analytics, North Star, HEART, activation and retention

### HEART + Goals-Signals-Metrics (Rodden, Hutchinson, Fu, CHI 2010) [read, verbatim] https://research.google.com/pubs/archive/36299.pdf
- Categories: **Happiness** (attitudinal: satisfaction, perceived ease), **Engagement** (frequency,
  intensity, depth per user over time), **Adoption** (new users in a period), **Retention** (users of
  one period still present later), **Task success** (efficiency, effectiveness, error rate).
- Not every category applies; use the framework to decide explicitly what to include or exclude
  (Engagement may be meaningless in enterprise tools where use is mandatory).
- Report Engagement as an average per user, not a total, because totals rise with user count.
- What counts as "using" varies; adopting may require completing a key task.
- **Goals, then Signals, then Metrics**: goals first, without worrying yet about measurability; signals
  must be sensitive and specific to the goal; failure is often easier to detect than success
  (abandonment, undo); normalise raw counts into ratios, percentages or per-user averages.
- Metrics must be triangulated with usability and field studies. They complement PULSE metrics (page
  views, uptime, latency, seven-day actives, earnings).

### North Star (Amplitude) [read] https://amplitude.com/blog/product-north-star-metric
- One metric capturing the value customers get, a leading indicator of future success, plus 3 to 5
  input metrics the team can influence (heuristic: breadth, depth, frequency, efficiency).
- Pick one game: attention, transaction or productivity. DAU or registered users say nothing about
  value; revenue and ARPU are lagging.

### Lean Analytics (Croll & Yoskovitz) [secondary]
One Metric That Matters per stage: empathy, stickiness, virality, revenue, scale; stage gates
(optimising virality before stickiness spreads a product people abandon); business-model benchmarks.
https://medium.com/lean-stack/lean-analytics-the-one-metric-that-matters-and-other-provocations-fd3006aab17 ;
https://umbrex.com/resources/frameworks/marketing-frameworks/lean-analytics-stages-empathy-stickiness-virality-revenue-scale/
No page from leananalyticsbook.com was read.

### Retention definition (Amplitude) [read] https://amplitude.com/blog/define-these-two-inputs-for-your-retention-rate-formula
- Two inputs: the **critical event** (the action you most want users to perform, not app open) and the
  **product usage interval** (time for most users to repeat it: chart a 60-day cohort and take the
  point where 80% repeated it).
- N-day (event on a specific day), unbounded (on a day or later), bracket (within custom windows).

### Activation definition
- PostHog: activation is the set of early actions after which users are much more likely to still be
  using the product months later; not one guessed "aha" event; validate a candidate by comparing the
  retention of those who did it with average retention; window differs per product (30 vs 14 days in
  their example). [not verified: search summary of https://posthog.com/product-engineers/activation-metrics
  and https://posthog.com/newsletter/wtf-is-activation ; the page body did not load in my fetch]
- Reforge: setup moment, aha moment, habit moment; define the habit first and work backwards.
  [secondary] https://www.conordewey.com/blog/reforge-engagement-retention/ ;
  https://www.elenaverna.com/p/hey-b2b-i-bet-you-are-measuring-activation

### Rules most often gotten wrong
- Totals instead of per-user rates. [read, HEART]
- Retention measured on "opened the app" instead of the critical event. [read, Amplitude]
- An activation event declared, never checked against retention. [not verified, PostHog]
- Several North Stars, or a lagging one. [read, Amplitude]
- Using all five HEART categories by default. [read, HEART]

### When not to use [inferred]
North Star and Lean Analytics stages are company-level; for a single feature use GSM with one goal.
Retention curves need cohorts of at least dozens over several usage intervals; earlier, track the
critical-event count per user and qualitative evidence.

---

## 9. NN/g: usability testing, heuristic evaluation, discovery, journey mapping

### Usability testing
- **Number of users**: about 5 per round finds ~85% of problems, under iterative test-fix-retest;
  problems found = N(1 − (1 − L)^n), L ≈ 31%; only for comparable users; 3 to 4 per group with two
  groups, 3 per group with three or more; spread budget across many small tests (15 users = three
  rounds of five). Quantitative studies ~20 users, card sorting ~15 (linked follow-ups). [read]
  https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/
  [inferred from that formula] 3 users find about 1 − 0.69³ ≈ 67% of problems.
- **Task writing**: realistic (they would really do it; ideally recruit people with the real goal),
  actionable (do it, don't tell me how you would), no clues or step descriptions, don't reuse the UI's
  words, but specific (date, time, person). [not verified: search summary of
  https://www.nngroup.com/articles/task-scenarios-usability-testing/ ] "See what users do, not hear
  what they would do" (Amy Schade, top-10 task mistakes) [not verified].
- **Think-aloud**: participants use the system while continuously verbalising; cheap and robust; a
  handful of users in about a day; downsides: unnatural, filtered statements, prompts bias behaviour,
  no detailed statistics. Facilitator: representative users and tasks, keep quiet, prompt to keep
  talking without putting words in their mouths, discard sections you biased. [read]
  https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/
- **Moderator rules**: talk only for a real question, an undecipherable comment, or a visible stall;
  when unsure count to 10 silently; never answer directly; use **echo** (repeat their last words as a
  question), **boomerang** ("What do you think?"), **Columbo** (start a question and trail off). [read]
  https://www.nngroup.com/articles/talking-to-users/

### Heuristic evaluation [read] https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/
Prepare (team, scope, documentation), evaluate **independently** (1 to 2 h, learn then inspect), then
consolidate (affinity) and discuss. Ideally 3 to 5 evaluators who don't see each other's findings
first. Uses Nielsen's 10 heuristics. It cannot replace user research; a violation is not necessarily a
problem; heuristics are guidelines, not laws.

### Discovery phase [read] https://www.nngroup.com/articles/discovery-phase/
Preliminary research of the problem space: users and needs, problem causes, constraints, shared vision
("what does success look like?"). Activities: interviews, diary and field studies, surveys,
stakeholder interviews, workshops including assumption mapping. 3 to 7 people. Outputs: evidence-backed
problem statement, journey maps or service blueprints, user-need statements, sometimes a decision not
to proceed. Do it when unknowns block progress or the team is not aligned.

### Journey mapping [read] https://www.nngroup.com/articles/customer-journey-mapping/
One actor, one scenario with a goal, phases, actions / mindsets / emotions, touchpoints and channels,
insights, ownership, opportunities. Tie it to a business goal; base it on qualitative research
(quantitative data "cannot build a story" alone); synthesise before visual design; keep it a living
document; the collaborative act is the main value.

### Rules most often gotten wrong
- Treating 5 users as a fixed sample for every study, including quantitative ones. [read]
- Tasks that give the path away or ask "what would you click?". [not verified]
- Answering participants' questions or rescuing them. [read]
- One person doing a "heuristic evaluation" and calling it a test. [read: 3 to 5, cannot replace research]
- Journey maps from assumptions, several personas on one map. [read]

### When not to use [inferred]
Heuristic evaluation needs several evaluators: solo, it becomes a self-review checklist. Journey maps
pay off for multi-touchpoint services, not for one screen.

---

## 10. Cross-method notes for the existing 7-skill framework [inferred unless tagged]

| Skill | Matches the sources | Gaps the sources point to |
|---|---|---|
| product-method router | nothing specific | Route on the riskiest unknown: problem unknown → interviews (Torres/Mom Test/switch); solution risk → prototype type per Cagan risk; usability → NN/g test; impact → metrics or A/B only if thousands of units. |
| problem-brief | Shape Up problem = one specific story + baseline [read]; Cagan assessment questions [read] | Add the outcome type (product outcome, not traction) [read Torres]; source opportunities from real past stories, not imagination [read]; solution-in-disguise test [read]. |
| prioritization (RICE + appetite) | Appetite as a budget, not an estimate [read Shape Up] | RICE is not in any of these sources (Intercom's). Torres says **don't assess effort when choosing the opportunity** [read]; effort enters at the appetite and solution stage. Shape Up: no backlog, "maybe some day" [read]. |
| shape-solution (3 options + 4 risks) | Torres: ≥3 solutions, compare and contrast [read]; Cagan four risks [read]; Torres adds ethical [read] | Add: assumptions per option, importance × evidence map, test the riskiest with pre-set success criteria [read]; breadboard + fat-marker + rabbit holes + no-gos [read]; pick the prototype type by risk [read Cagan]. |
| user-test-protocol (10 min / 3 people / think-aloud) | Think-aloud, task-based [read NN/g] | 3 people ≈ 67% of problems by NN/g's formula vs ~85% at 5 [inferred from read formula]; fine if rounds repeat (NN/g favours many small rounds [read]). Add the three task rules [not verified] and echo / boomerang / Columbo, count to 10 [read]. 3 users per group only when there are ≥3 groups [read]. |
| metrics-plan (one value number + guardrails) | OEC + guardrails [read Kohavi]; North Star [read]; GSM [read HEART] | Define the critical event and usage interval [read Amplitude]; normalise per user [read HEART]; validate activation against retention [not verified PostHog]; separate organisational vs trust guardrails [read ch. 1 / encyclopedia]. |
| ship-and-learn | Shape Up: compare to baseline, circuit breaker [read] | State traffic: A/B only with thousands of units, else before/after with guardrails, labelled non-causal [read + inferred]; SRM and no peeking if testing [read]; Twyman's law on surprising wins [read]; decide from several signals, not one [read Torres]. |
