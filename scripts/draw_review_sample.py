"""Draw the review sample (protocol section 8; protocol/prompts/qc_review.md).

    python scripts/draw_review_sample.py SEED

Takes the latest version of each in-scope record: all confidence C records, all records with a
budget, and a random 10% (at least one per country) of the rest, drawn with the given integer seed.
Writes data/review/sample_<today>_seed<SEED>.csv.
"""
import csv
import json
import math
import random
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def latest():
    recs = {}
    for p in sorted((ROOT / "data" / "records").glob("*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            recs[r["record_id"]] = r
    return [r for r in recs.values() if r.get("in_scope") == "yes"]


def main(seed):
    rng = random.Random(seed)
    rows = []
    by_country = {}
    for r in latest():
        if r["confidence"] == "C":
            rows.append((r, "confidence C"))
        elif r["budget_amount"] not in ("NF", "NA"):
            rows.append((r, "budget"))
        else:
            by_country.setdefault(r["country"], []).append(r)
    for iso, rs in sorted(by_country.items()):
        rs = sorted(rs, key=lambda r: r["record_id"])
        for r in rng.sample(rs, max(1, math.ceil(0.1 * len(rs)))):
            rows.append((r, "random 10%"))
    out = ROOT / "data" / "review" / f"sample_{date.today().isoformat()}_seed{seed}.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["record_id", "record_version", "country", "reason"])
        for r, why in sorted(rows, key=lambda x: x[0]["record_id"]):
            w.writerow([r["record_id"], r["record_version"], r["country"], why])
    print(f"{len(rows)} records in {out}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(int(sys.argv[1]))
