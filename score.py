#!/usr/bin/env python3
"""
feed-score: score a threat-intelligence feed on four factors, get one number back.

Most "best OSINT feed" lists rank by vibes. This scores a feed on the four things that
actually decide whether it's worth ingesting: how fresh it is, whether you can trust it,
whether a machine can read it, and whether it carries enough context to act on. Each is
0-5; the score is their sum over 20, so 1.0 is a feed you wire in without thinking and
0.4 is one you filter hard or skip.

    python3 score.py --timely 5 --credible 5 --structured 5 --actionable 5
    python3 score.py --file feeds.json     # batch-score a JSON array of feeds

Apache-free, dependency-free. MIT licensed. Built by Skein, the team behind pir-score
and the Relevance Digest - if you want the feeds scored AND filtered to your assets
automatically, that's what those do.
"""
from __future__ import annotations

import argparse
import json
import sys

FACTORS = ("timely", "credible", "structured", "actionable")
FACTOR_HELP = {
    "timely": "update frequency - 5 = continuous, 1 = stale/irregular",
    "credible": "source reputation - 5 = authoritative (CISA), 1 = anonymous",
    "structured": "machine-readability - 5 = STIX/TAXII/JSON, 1 = prose only",
    "actionable": "context per item - 5 = carries TTPs/why/what-to-do, 1 = raw IOCs",
}


def score(timely: int, credible: int, structured: int, actionable: int) -> float:
    vals = [timely, credible, structured, actionable]
    for v in vals:
        if not (0 <= v <= 5):
            raise ValueError("each factor must be 0-5")
    return round(sum(vals) / 20, 2)


def band(s: float) -> str:
    if s >= 0.85:
        return "Tier A - wire it in, machine-read it"
    if s >= 0.70:
        return "Tier B - useful, analyst-read or filter"
    if s >= 0.55:
        return "Tier C - discovery only, never trust raw"
    return "skip - costs more attention than it returns"


def _one(args) -> int:
    s = score(args.timely, args.credible, args.structured, args.actionable)
    print(f"score: {s}  ->  {band(s)}")
    return 0


def _batch(path: str) -> int:
    with open(path, encoding="utf-8") as f:
        feeds = json.load(f)
    rows = []
    for fd in feeds:
        s = score(*(int(fd.get(k, 0)) for k in FACTORS))
        rows.append((s, fd.get("name", "?")))
    for s, name in sorted(rows, reverse=True):
        print(f"{s:>5}  {name:<32} {band(s)}")
    return 0


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description="Score a threat-intel feed 0.0-1.0 on four factors.")
    for f in FACTORS:
        p.add_argument(f"--{f}", type=int, default=None, help=FACTOR_HELP[f])
    p.add_argument("--file", help="JSON array of feeds with the four factor keys + name")
    args = p.parse_args(argv[1:])
    if args.file:
        return _batch(args.file)
    if any(getattr(args, f) is None for f in FACTORS):
        p.print_help()
        return 2
    return _one(args)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
