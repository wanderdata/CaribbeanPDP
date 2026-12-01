"""Check records, search logs and resolved entities against protocol/codebook.yaml.

    python scripts/validate.py                 # check everything under data/
    python scripts/validate.py --base REF      # also check that data/records/ is append-only since REF

Exit status 1 if any error is found. Run in CI on every push (protocol section 8).
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("PDP_ROOT", Path(__file__).resolve().parents[1]))
CODEBOOK = yaml.safe_load((ROOT / "protocol" / "codebook.yaml").read_text(encoding="utf-8"))
SENT = set(CODEBOOK["sentinels"])
URL = re.compile(r"^https?://\S+$")
RID = re.compile(r"^([A-Z]{3})-(\d{4})$")


def countries():
    with open(ROOT / "protocol" / "units" / "countries.csv", encoding="utf-8") as f:
        return {r["iso3"] for r in csv.DictReader(f)}


def check_value(name, spec, v, errs, where):
    if v is None or (isinstance(v, str) and v.strip() == ""):
        if spec.get("required"):
            errs.append(f"{where}: {name} is blank (use NF or NA)")
        return
    allowed_sent = set(spec.get("sentinels", []))
    if isinstance(v, str) and v in SENT:
        if v not in allowed_sent:
            errs.append(f"{where}: {name} may not be {v}")
        return
    t = spec.get("type")
    if t == "category":
        vals = set(map(str, spec.get("values", {}))) if "values" in spec else set()
        if "values_from" in spec:
            vals = countries()
        if str(v) not in vals:
            errs.append(f"{where}: {name}={v!r} not in permitted values")
    elif t == "integer":
        if not (isinstance(v, int) or (isinstance(v, str) and v.isdigit())):
            errs.append(f"{where}: {name}={v!r} is not an integer")
            return
        lo, hi = spec.get("range", [None, None])
        if lo is not None and not lo <= int(v) <= hi:
            errs.append(f"{where}: {name}={v} outside {lo}-{hi}")
    elif t == "number":
        try:
            float(v)
        except (TypeError, ValueError):
            errs.append(f"{where}: {name}={v!r} is not a number")
    elif t == "date":
        try:
            date.fromisoformat(str(v))
        except ValueError:
            errs.append(f"{where}: {name}={v!r} is not a date (YYYY-MM-DD)")
    elif t == "url":
        if not URL.match(str(v)):
            errs.append(f"{where}: {name}={v!r} is not a URL")


def check_records(errs, warns):
    fields = CODEBOOK["fields"]
    seen = {}
    names = {}
    entities_with_records = set()
    for path in sorted((ROOT / "data" / "records").glob("*.jsonl")):
        iso = path.stem
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            where = f"{path.name}:{n}"
            if not line.strip():
                errs.append(f"{where}: empty line")
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError as e:
                errs.append(f"{where}: invalid JSON ({e})")
                continue
            unknown = set(r) - set(fields)
            if unknown:
                errs.append(f"{where}: unknown fields {sorted(unknown)}")
            for name, spec in fields.items():
                check_value(name, spec, r.get(name), errs, where)
            m = RID.match(str(r.get("record_id", "")))
            if not m or m.group(1) != iso or r.get("country") != iso:
                errs.append(f"{where}: record_id, country and file name must agree ({r.get('record_id')})")
            key = r.get("record_id")
            ver = r.get("record_version")
            prev = seen.get(key, 0)
            if isinstance(ver, int) and ver != prev + 1:
                errs.append(f"{where}: {key} version {ver} follows version {prev}")
            if isinstance(ver, int) and ver > 1 and not str(r.get("change_reason", "")).strip():
                errs.append(f"{where}: {key} version {ver} has no change_reason")
            seen[key] = ver if isinstance(ver, int) else prev
            if r.get("budget_amount") in SENT:
                for b in ("budget_currency", "budget_year", "budget_basis", "budget_source"):
                    if r.get(b) not in SENT:
                        errs.append(f"{where}: budget_amount is {r.get('budget_amount')} but {b} is {r.get(b)!r}")
            if r.get("evaluation") == "none_found" and r.get("evaluation_source") != "NA":
                errs.append(f"{where}: evaluation_source must be NA when evaluation is none_found")
            if r.get("evaluation") not in (None, "none_found") and r.get("evaluation_source") == "NA":
                errs.append(f"{where}: evaluation {r.get('evaluation')} needs an evaluation_source")
            if ver == 1:
                norm = re.sub(r"\W+", " ", str(r.get("initiative_name", "")).lower()).strip()
                if (iso, norm) in names:
                    warns.append(f"{where}: possible duplicate of {names[(iso, norm)]} ({r.get('initiative_name')})")
                names[(iso, norm)] = key
            entities_with_records.add(r.get("entity_id"))
    return seen, entities_with_records


def check_csv(path, spec_fields, errs):
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        missing = set(spec_fields) - set(rd.fieldnames or [])
        if missing:
            errs.append(f"{path.name}: missing columns {sorted(missing)}")
        for n, r in enumerate(rd, start=2):
            for name, spec in spec_fields.items():
                check_value(name, spec, r.get(name), errs, f"{path.name}:{n}")
            rows.append(r)
    return rows


def check_append_only(base, errs):
    out = subprocess.run(["git", "diff", "--unified=0", base, "--", "data/records/"], cwd=ROOT,
                         capture_output=True, text=True)
    if out.returncode:
        errs.append(f"git diff against {base} failed: {out.stderr.strip()}")
        return
    for line in out.stdout.splitlines():
        if line.startswith("-") and not line.startswith("---"):
            errs.append(f"data/records/ is append-only: a line was changed or removed since {base}: {line[:100]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", help="git ref to check append-only records against")
    a = ap.parse_args()
    errs, warns = [], []
    _, ents = check_records(errs, warns)
    logged = set()
    for p in sorted((ROOT / "data" / "search_logs").glob("*.csv")):
        logged |= {r["entity_id"] for r in check_csv(p, CODEBOOK["search_log_fields"], errs)}
    missing = sorted(e for e in ents - logged if e)
    for e in missing:
        errs.append(f"entity {e} has records but no search log line")
    res = ROOT / "data" / "entities" / "resolved_entities.csv"
    if res.exists():
        check_csv(res, CODEBOOK["resolved_entity_fields"], errs)
    if a.base:
        check_append_only(a.base, errs)
    for w in warns:
        print("WARNING", w)
    for e in errs:
        print("ERROR", e)
    print(f"{len(errs)} errors, {len(warns)} warnings")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
