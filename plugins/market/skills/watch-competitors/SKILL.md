---
name: watch-competitors
description: Watch a few competitors' public pricing, release notes, product pages and positioning over time with saved snapshots, dated diffs and cautious interpretation: report changed, not changed or unreadable, never turn a failed fetch into "no change", and alert only on material verified changes. Use to set up or run a recurring competitor watch, when asked "what changed at X?", or before repositioning against a competitor.
license: MIT
---

# Watch competitors: verified changes, not speculation

Competitor watching goes wrong in two ways: noise (every layout tweak becomes an alert) and fiction (one job post becomes a "strategic pivot"). This skill keeps dated snapshots, compares like with like, and separates the fact of a change from its interpretation. The idea of a competitor-monitoring skill comes from Shawn Pang's startup-founder-skills (MIT); this method is written for provenance first.

## Inputs

- Your product's segment, the competitors and close alternatives to watch (a few, not twenty).
- The public pages allowed for each: pricing, changelog or release notes, product pages, documentation, public announcements.
- The previous snapshots, if any, and the cadence (weekly is often enough).

## Steps

1. **Define the surface**: for each competitor, the exact pages to watch and what counts as a meaningful change (a price, a plan limit, a new feature, a removed feature, a new target customer). Done when each page has its rule.
2. **Fetch and snapshot**, politely: a bounded number of requests, within the site's terms. For each page keep the URL, the time fetched, a hash of the content and a stable text excerpt.
3. **Compare like with like**: the new snapshot against the previous one of the same page. Ignore layout and tracking noise. A page that could not be fetched is **unreadable**, never "no change".
4. **Verify a change** before reporting it: confirm it on the original page, check the date, and look for a dated announcement.
5. **Interpret cautiously**: the fact first ("the team plan went from 10 to 5 seats"), then a hypothesis, then the competing explanations. One job post or one blog article is not a strategy.
6. **Report and alert**: each page is changed, not changed or unreadable; the dated diff; the hypothesis; what it means for you, if anything. Alert only on a material, verified change.

Template: [assets/template.md](assets/template.md).

## Writing the document

- The fact and its two dated versions first; interpretation after, labelled as such.
- No threat scores; say what the change means for your product, or that it means nothing yet.
- Short: one line per unchanged page.

## Mistakes, and what to do instead

- A fetch error reported as "no change". Mark it unreadable.
- Alerting on every redesign. Define meaningful changes per page.
- A strategy read from one job post. Give competing explanations.
- Scraping behind logins or copying private data. Public pages only.
- Twenty competitors. Watch the few that your users actually compare you with.

## Ready for the next step when

- [ ] Each watched page has a rule for what counts as a change.
- [ ] Every snapshot has a URL, a fetch time, a hash and an excerpt.
- [ ] Every page is changed, not changed or unreadable; no failed fetch reads as unchanged.
- [ ] Every reported change is verified, dated, and separated from its interpretation.

## Worked example (illustration)

Weekly watch of three alternatives to a form-builder product, two pages each. This week: competitor A's pricing page changed, the free plan dropped from 3 forms to 1 (two dated snapshots, and a changelog entry the same day). Hypothesis: pushing free users to pay; competing explanation: abuse of the free plan, mentioned in their forum. Competitor B: no change. Competitor C: pricing page unreadable (timeout), checked again the next day. Alert sent for A only.

## Next step

A change that affects your users' choices goes to `map-market` for the next update of the map.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/watch-competitors/](../../evals/watch-competitors/).
