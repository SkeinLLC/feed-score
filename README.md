# feed-score

Score a threat-intelligence feed on four factors. Get one number back.

Most "best OSINT feeds" lists rank by reputation and vibes. This scores a feed on the four things that decide whether it earns a slot in your pipeline:

- **Timely** — how fresh is it? Continuous beats daily beats whenever-they-remember.
- **Credible** — can you trust the origin? CISA is a 5; an anonymous pastebin is a 1.
- **Structured** — can a machine read it? STIX/TAXII/JSON is a 5; a prose blog is a 1.
- **Actionable** — does each item carry enough context to do something, or is it a bare IOC dump?

Each is 0–5. The score is their sum over 20, so 1.0 is a feed you wire in without thinking and 0.4 is one you skip.

```bash
python3 score.py --timely 5 --credible 5 --structured 5 --actionable 5
# score: 1.0  ->  Tier A - wire it in, machine-read it

python3 score.py --file feeds.json
# batch-score a JSON array, ranked
```

## Why bother scoring at all

A feed you ingest but can't trust, can't parse, or can't act on costs you attention every morning and gives nothing back. Scoring forces the question before you wire it in. Tier A gets machine-read; Tier B gets an analyst's eye or a hard filter; Tier C is discovery only and never trusted raw.

## Where this came from

`feed-score` is the scoring rubric behind Skein's Source Vault — the shared source catalog feeding our intel products. If you want feeds that are scored *and* filtered to your own assets automatically, ten items a morning instead of a firehose, that's [Relevance Digest](https://relevance-digest.skein.example). The same relevance engine (pir-score) is open too.

MIT licensed. PRs welcome — especially additional factor definitions or per-feed scoring data.
