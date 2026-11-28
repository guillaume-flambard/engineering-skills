---
name: mine-reviews
description: Mine public customer reviews, issues and discussions for verifiable pain points, switching triggers and what users value, with a sampling rule set before collection, positive and negative reviews alike, duplicates and single threads counted once, and no prevalence or demand invented beyond the sample. Use when asked what users say about a product or competitors, for voice-of-customer research, pain points, switching reasons, or before positioning against a competitor.
license: MIT
---

# Mine reviews: what users say, counted honestly

Public reviews and issues are cheap evidence, and easy to misread: the angriest voices dominate, one thread can repeat the same complaint fifty times, and a bad rating says nothing about willingness to pay. This skill turns them into themes you can defend. The idea of a review-mining skill comes from Shawn Pang's startup-founder-skills (MIT); this method is written for evidence first.

## Inputs

- The decision the research informs, the segment, and the products or competitors to study.
- The time window (recent reviews matter more).
- Sources that fit the audience: issues and discussions for developer tools, review platforms for business software, app stores for consumer apps, within each site's terms and rate limits.

## Steps

1. **Set the sampling rule before collecting**: which sources, which window, how many reviews per product, and a mix of negative, neutral and positive. Done when the rule is written.
2. **Collect and record** each item with its locator, date, author or thread, rating, and the exact excerpt. Read the original, not a snippet.
3. **Deduplicate**: copied posts, templates, cross-posts, one person on several accounts, many replies in one thread. Count unique authors and independent origins, not posts.
4. **Extract** for each item: the job the person was trying to do, the pain, its severity (annoyance, workaround, deal-breaker, reason to switch), and any workaround they describe. From positive reviews, extract what people would miss.
5. **Group into themes** only after reading: two complaints belong together when they describe the same problem, not the same words. For each theme look for counter-examples.
6. **Report the sample honestly**: how many items, from where, over which period, what was not reachable, and the biases you know of (who writes reviews, which platform).
7. **Hand over**: themes worth deciding on go to `verify-evidence` for a dossier, then to `qualify-opportunity`.

Template: [assets/template.md](assets/template.md).

## Writing the document

- Exact quotes with their source and date; no paraphrase presented as a quote.
- Counts as observed in the sample ("12 unique authors out of 80 reviews read"), never extrapolated to the market.
- Plain words; severity in words, not invented scores.

## Mistakes, and what to do instead

- Reading only one-star reviews. Sample positives and neutrals too.
- Fifty posts in one thread counted as fifty. Count unique authors and origins.
- "40% of users hate X". Say how many in the sample, and that the sample is not the market.
- Stars or upvotes as proof of demand. They show pain, not payment.
- Quoting from a search result page. Open and quote the original.

## Ready for the next step when

- [ ] The sampling rule was written before collection.
- [ ] Every item has a locator, a date and an exact excerpt.
- [ ] Themes count unique authors and independent origins, with counter-examples.
- [ ] The sample, its gaps and its biases are stated.

## Worked example (illustration)

Question: why do small teams leave a project-management tool? Rule: 20 reviews per product from two review sites, last 12 months, 10 negative, 5 neutral, 5 positive. After deduplication, 68 items from 61 authors. Theme "too heavy for a team of three": 14 authors, severity reason to switch, counter-example: 3 small teams praising its templates. Not reachable: one site's reviews behind a login. Bias: reviewers skew to people asked by the vendor to review. Handed over: the "too heavy" theme, for a dossier.

## Next step

Take the strongest themes to `verify-evidence`.

## Evals

Trigger cases, quality cases and the last scores, in the plugin's eval folder: [evals/mine-reviews/](../../evals/mine-reviews/).
