# The feed-score methodology

A defensible way to decide whether a threat-intel feed earns a slot in your pipeline. Four factors, each 0–5, summed over 20.

## The four factors

### Timely (0–5)
How fresh is the data when it reaches you?
- 5 — continuous / near-real-time (push, streaming, sub-hour)
- 4 — multiple times a day
- 3 — daily
- 2 — weekly
- 1 — irregular or visibly stale
- 0 — abandoned

### Credible (0–5)
Can you defend trusting the origin to leadership?
- 5 — authoritative (national CERT, CISA, named vendor research with methodology)
- 4 — established community platform with curation (OTX, MISP communities)
- 3 — known researcher or reputable aggregator
- 2 — community-submitted, lightly moderated
- 1 — anonymous or unverifiable
- 0 — known to be polluted

### Structured (0–5)
Can a machine ingest it without scraping heroics?
- 5 — STIX/TAXII, well-formed JSON/CSV with stable schema
- 4 — JSON/CSV, minor quirks
- 3 — RSS/Atom with usable fields
- 2 — HTML with predictable structure
- 1 — prose / PDF
- 0 — images or unparseable

### Actionable (0–5)
Does each item carry enough context to do something?
- 5 — TTPs, affected products, why-it-matters, recommended action
- 4 — good context, some enrichment
- 3 — indicators with type + first-seen + basic tags
- 2 — indicators with minimal metadata
- 1 — bare IOCs, no context
- 0 — noise

## Score and bands

`vault_score = (timely + credible + structured + actionable) / 20`

- **≥ 0.85 — Tier A.** Wire it in, machine-read it, trust it into automated scoring.
- **0.70–0.84 — Tier B.** Useful, but analyst-read or put behind a hard relevance filter.
- **0.55–0.69 — Tier C.** Discovery only. Never trust raw; always filter before use.
- **< 0.55 — skip.** It costs more attention than it returns.

## A worked example

CISA KEV: timely 5 (updated on exploitation), credible 5 (authoritative), structured 5 (clean JSON), actionable 5 (named product + due date + why). Score 1.0 → Tier A.

A curated researcher list on social: timely 5, credible 3, structured 1, actionable 2. Score 0.55 → Tier C. Real early signal, but you filter it hard before any of it reaches a decision.

## Honest limits

The factors are judgment calls, not measurements — two analysts may score the same feed a point apart, and that's fine; the bands are wide enough to absorb it. The rubric tells you whether to *ingest* a feed, not whether a given *item* is relevant to you. Relevance is a separate problem (that's what pir-score does). Score the feed once a quarter; relevance is scored every morning.
