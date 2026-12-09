"""Write the summary tables used in section 5 of the report from the stage 1 records.

    python scripts/summarise.py           # write data/summary/*.csv
    python scripts/summarise.py --check   # fail if the committed tables are out of date (used in CI)

Counts are numbers of initiatives (latest version of each record, in scope). Budgets are not
summed: they are in different currencies and bases, and the protocol forbids conversion.
Production types follow protocol/units/countries.csv; records filed under REG are shown as
"Regional bodies".
"""
import csv
import io
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "summary"
CB = yaml.safe_load((ROOT / "protocol" / "codebook.yaml").read_text(encoding="utf-8"))["fields"]

FIELDS = list(CB["field_of_action"]["values"])
INSTR_GROUP = {"grant_subsidy": "Grants and subsidies", "credit_guarantee_equity": "Credit, guarantees and equity",
               "tax_incentive": "Tax incentives", "technical_assistance": "Technical assistance and training",
               "facility_infrastructure": "Other instruments", "information_promotion": "Other instruments",
               "regulation_standard": "Other instruments", "coordination": "Other instruments"}
INSTR_ORDER = ["Grants and subsidies", "Credit, guarantees and equity", "Tax incentives",
               "Technical assistance and training", "Other instruments"]
FUNDER_GROUP = {"domestic_public": "Domestic public budget", "regional_body": "Regional body",
                "dfi_donor": "Development bank or donor", "private": "Private or not found", "NF": "Private or not found"}
FUNDER_ORDER = ["Domestic public budget", "Regional body", "Development bank or donor", "Private or not found"]
SECTORS = list(CB["sector_target"]["values"])

# Lender groups for initiatives financed by development banks and donors (C-020): the group of the first
# funder named in funder_name (the main funder when several are listed).
LENDER_KEYS = [
    ("IDB Group", ["Inter-American Development Bank", "IDB", "Compete Caribbean"]),
    ("World Bank Group", ["World Bank", "International Finance Corporation", "IFC", "IDA", "IBRD"]),
    ("European Union", ["European Union", "European Investment Bank", "EDF"]),
    ("Climate and environment funds", ["Green Climate Fund", "Global Environment Facility"]),
    ("United Nations agencies", ["International Fund for Agricultural Development", "Food and Agriculture",
                                 "United Nations"]),
    ("France", ["Agence Française", "Proparco"]),
    ("Taiwan", ["Taiwan"]),
    ("Canada", ["Global Affairs Canada", "FinDev Canada"]),
    ("United States", ["U.S. ", "United States", "USAID"]),
    ("China", ["People's Republic of China"]),
    ("United Kingdom", ["UK FCDO", "FCDO"]),
    ("Other multilateral", ["CAF", "Central American Bank"]),
    ("Other bilateral", ["Government of", "Swedish", "GIZ"]),
]
LENDER_ORDER = [k for k, _ in LENDER_KEYS]
BANDS = [(0, 1e6, "Under 1 million"), (1e6, 5e6, "1 to 5 million"), (5e6, 20e6, "5 to 20 million"),
         (20e6, float("inf"), "20 million or more")]


def lender(name):
    """Group of the first funder named; raises if no rule matches, so new names are classified explicitly."""
    hits = [(name.find(k), g) for g, keys in LENDER_KEYS for k in keys if k in name]
    if not hits:
        raise ValueError(f"no lender group for funder_name {name!r}")
    return min(hits)[1]


def records():
    latest = {}
    for p in sorted((ROOT / "data" / "records").glob("*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            k = r["record_id"]
            if k not in latest or r["record_version"] > latest[k]["record_version"]:
                latest[k] = r
    return [r for r in latest.values() if r.get("in_scope", "yes") == "yes"]


def countries():
    with open(ROOT / "protocol" / "units" / "countries.csv", encoding="utf-8") as f:
        return {r["iso3"]: r for r in csv.DictReader(f)}


def tables():
    R = records()
    C = countries()
    ptype = lambda iso: C[iso]["production_type"]
    T = {}

    # field of action x instrument group (graph: what the region does)
    rows = []
    for f in FIELDS:
        c = Counter(INSTR_GROUP[r["instrument_type"]] for r in R if r["field_of_action"] == f)
        rows.append([f, CB["field_of_action"]["values"][f]] + [c[g] for g in INSTR_ORDER] + [sum(c.values())])
    T["field_instrument"] = (["field", "label"] + INSTR_ORDER + ["total"], rows)

    # funder by field and by instrument group
    rows = []
    for f in FIELDS:
        c = Counter(FUNDER_GROUP[r["main_funder"]] for r in R if r["field_of_action"] == f)
        rows.append([f, CB["field_of_action"]["values"][f]] + [c[g] for g in FUNDER_ORDER] + [sum(c.values())])
    T["funder_by_field"] = (["field", "label"] + FUNDER_ORDER + ["total"], rows)
    rows = []
    for g in INSTR_ORDER:
        c = Counter(FUNDER_GROUP[r["main_funder"]] for r in R if INSTR_GROUP[r["instrument_type"]] == g)
        rows.append([g] + [c[x] for x in FUNDER_ORDER] + [sum(c.values())])
    T["funder_by_instrument"] = (["instrument"] + FUNDER_ORDER + ["total"], rows)

    # donor share by country (share of initiatives whose funder is known)
    rows = []
    for iso in C:
        rr = [r for r in R if r["country"] == iso]
        if not rr:
            continue
        c = Counter(r["main_funder"] for r in rr)
        known = len(rr) - c["NF"]
        rows.append([iso, C[iso]["name"], ptype(iso), len(rr), c["domestic_public"], c["regional_body"],
                     c["dfi_donor"], c["private"], c["NF"], known,
                     round(100 * c["dfi_donor"] / known, 1) if known else "",
                     round(100 * (c["dfi_donor"] + c["regional_body"]) / known, 1) if known else ""])
    T["funder_by_country"] = (["iso3", "name", "production_type", "records", "domestic_public", "regional_body",
                               "dfi_donor", "private", "not_found", "known_funder", "donor_share_pct",
                               "donor_or_regional_share_pct"], rows)

    # donor-financed initiatives by executing level
    c = Counter(r["level"] for r in R if r["main_funder"] == "dfi_donor")
    T["donor_by_level"] = (["level", "records"], [[k, c[k]] for k in ("national", "subnational", "regional", "external")])

    # target sector by production type
    groups = list(dict.fromkeys(ptype(i) for i in C))
    rows = []
    for g in groups:
        c = Counter(r["sector_target"] for r in R if ptype(r["country"]) == g)
        rows.append([g] + [c[s] for s in SECTORS] + [sum(c.values())])
    c = Counter(r["sector_target"] for r in R)
    rows.append(["All"] + [c[s] for s in SECTORS] + [sum(c.values())])
    T["sector_by_type"] = (["production_type"] + SECTORS + ["total"], rows)

    # information available in the records, by production type
    rows = []
    for g in groups + ["All"]:
        rr = [r for r in R if g == "All" or ptype(r["country"]) == g]
        bud_app = [r for r in rr if r["budget_amount"] != "NA"]
        bud = [r for r in bud_app if r["budget_amount"] != "NF"]
        rows.append([g, len(rr), len(bud), len(bud_app), round(100 * len(bud) / len(bud_app), 1),
                     sum(r["start_year"] != "NF" for r in rr), round(100 * sum(r["start_year"] != "NF" for r in rr) / len(rr), 1),
                     sum(r["evaluation"] not in ("none_found", "NF") for r in rr),
                     sum(r["confidence"] == "A" for r in rr), round(100 * sum(r["confidence"] == "A" for r in rr) / len(rr), 1),
                     sum(r["confidence"] == "C" for r in rr)])
    T["information"] = (["production_type", "records", "budget_found", "budget_applicable", "budget_found_pct",
                         "start_year_found", "start_year_found_pct", "evaluation_found", "confidence_A",
                         "confidence_A_pct", "confidence_C"], rows)

    # all initiatives by executing level
    c = Counter(r["level"] for r in R)
    T["level"] = (["level", "records"], [[k, c[k]] for k in ("national", "subnational", "regional", "external")])

    # fragmentation: initiatives of national and regional bodies (entity not a DON unit), distinct bodies
    # running them, and bodies running exactly one
    c = Counter(r["entity_id"] for r in R if not r["entity_id"].startswith("DON-"))
    T["fragmentation"] = (["item", "value"], [["initiatives", sum(c.values())], ["bodies", len(c)],
                                              ["bodies_with_one", sum(v == 1 for v in c.values())]])

    # budget found by main funder (initiatives with a budget line)
    rows = []
    for fu, lab in FUNDER_GROUP.items():
        rr = [r for r in R if r["main_funder"] == fu and r["budget_amount"] != "NA"]
        rows.append([fu, lab, sum(r["budget_amount"] != "NF" for r in rr), len(rr)])
    T["budget_by_funder"] = (["main_funder", "group", "budget_found", "budget_applicable"], rows)

    # main funder by target sector
    rows = []
    for sct in SECTORS:
        c = Counter(FUNDER_GROUP[r["main_funder"]] for r in R if r["sector_target"] == sct)
        rows.append([sct] + [c[x] for x in FUNDER_ORDER] + [sum(c.values())])
    T["funder_by_sector"] = (["sector"] + FUNDER_ORDER + ["total"], rows)

    # country tables for the app (C-020)
    isos = list(C) + ([] if "REG" in C else ["REG"])
    rr = lambda iso: [r for r in R if r["country"] == iso]
    rows = []
    for iso in isos:
        c = Counter(r["field_of_action"] for r in rr(iso))
        if c:
            rows.append([iso] + [c[f] for f in FIELDS] + [sum(c.values())])
    T["country_field"] = (["iso3"] + FIELDS + ["total"], rows)
    rows = []
    for iso in isos:
        c = Counter((INSTR_GROUP[r["instrument_type"]], FUNDER_GROUP[r["main_funder"]]) for r in rr(iso))
        rows += [[iso, g, f, c[(g, f)]] for g in INSTR_ORDER for f in FUNDER_ORDER if c[(g, f)]]
    T["country_instrument_funder"] = (["iso3", "instrument", "funder", "records"], rows)
    D = [r for r in R if r["main_funder"] == "dfi_donor"]
    rows = []
    for iso in isos:
        c = Counter(lender(r["funder_name"]) for r in D if r["country"] == iso)
        rows += [[iso, g, c[g]] for g in LENDER_ORDER if c[g]]
    T["country_lender"] = (["iso3", "lender_group", "records"], rows)
    rows = []
    for g in LENDER_ORDER:
        c = Counter(INSTR_GROUP[r["instrument_type"]] for r in D if lender(r["funder_name"]) == g)
        if c:
            rows.append([g] + [c[x] for x in INSTR_ORDER] + [sum(c.values())])
    T["lender_instrument"] = (["lender_group"] + INSTR_ORDER + ["total"], rows)
    rows = []
    for iso in isos:
        x = rr(iso)
        if not x:
            continue
        lv = Counter(r["level"] for r in x)
        own = Counter(r["entity_id"] for r in x if not r["entity_id"].startswith("DON-"))
        app = [r for r in x if r["budget_amount"] != "NA"]
        rows.append([iso, len(x)] + [lv[k] for k in ("national", "subnational", "regional", "external")] +
                    [sum(own.values()), len(own), sum(v == 1 for v in own.values()),
                     sum(r["budget_amount"] != "NF" for r in app), len(app),
                     sum(r["confidence"] == "A" for r in x)])
    T["country_profile"] = (["iso3", "records", "national", "subnational", "regional", "external",
                             "initiatives_own_bodies", "bodies", "bodies_with_one", "budget_found",
                             "budget_applicable", "confidence_A"], rows)
    # published budgets in US dollars, by size band (preliminary: bases differ, C-020)
    rows = []
    U = [r for r in R if r["budget_currency"] == "USD" and r["budget_amount"] not in ("NA", "NF")]
    for basis in ("allocated", "executed", "multi_year_total"):
        for fu in FUNDER_ORDER:
            c = Counter(next(b for lo, hi, b in BANDS if lo <= float(r["budget_amount"]) < hi)
                        for r in U if r["budget_basis"] == basis and FUNDER_GROUP[r["main_funder"]] == fu)
            if c:
                rows.append([basis, fu] + [c[b] for _, _, b in BANDS] + [sum(c.values())])
    T["budget_usd_bands"] = (["budget_basis", "funder"] + [b for _, _, b in BANDS] + ["total"], rows)

    # initiative register (C-021): latest version of each record in scope, with labels, for the app's explorer
    with open(ROOT / "data" / "entities" / "resolved_entities.csv", encoding="utf-8") as f:
        ent = {e["entity_id"]: e["entity_name"] for e in csv.DictReader(f)}
    reg = []
    for r in sorted(R, key=lambda r: (r["country"], r["record_id"])):
        reg.append([r["record_id"], r["record_version"], r["country"],
                    C[r["country"]]["name"] if r["country"] in C else "Regional bodies",
                    r["initiative_name"], r["lead_institution"], r["entity_id"], ent.get(r["entity_id"], ""),
                    r["field_of_action"], CB["field_of_action"]["values"][r["field_of_action"]],
                    r["instrument_type"], INSTR_GROUP[r["instrument_type"]], r["sector_target"],
                    CB["sector_target"]["values"][r["sector_target"]], r["level"], r["main_funder"],
                    FUNDER_GROUP[r["main_funder"]], r["funder_name"],
                    lender(r["funder_name"]) if r["main_funder"] == "dfi_donor" else "",
                    r["start_year"], r["status"], r["budget_amount"], r["budget_currency"], r["budget_year"],
                    r["budget_basis"], r["evaluation"], r["source_url"], r["source_type"], r["source_accessed"],
                    r["confidence"], r["notes"]])
    T["register"] = (["record_id", "record_version", "iso3", "country", "initiative_name", "lead_institution",
                      "entity_id", "entity_name", "field", "field_label", "instrument_type", "instrument_group",
                      "sector", "sector_label", "level", "main_funder", "funder_group", "funder_name", "lender_group",
                      "start_year", "status", "budget_amount", "budget_currency", "budget_year", "budget_basis",
                      "evaluation", "source_url", "source_type", "source_accessed", "confidence", "notes"], reg)

    # totals
    c = Counter(r["main_funder"] for r in R)
    known = len(R) - c["NF"]
    T["totals"] = (["item", "value"], [
        ["records", len(R)], ["countries_with_records", len({r["country"] for r in R} - {"REG"})],
        ["domestic_public", c["domestic_public"]], ["regional_body", c["regional_body"]],
        ["dfi_donor", c["dfi_donor"]], ["private", c["private"]], ["not_found", c["NF"]],
        ["known_funder", known], ["donor_share_pct", round(100 * c["dfi_donor"] / known, 1)],
        ["donor_or_regional_share_pct", round(100 * (c["dfi_donor"] + c["regional_body"]) / known, 1)],
        ["confidence_A", sum(r["confidence"] == "A" for r in R)], ["confidence_B", sum(r["confidence"] == "B" for r in R)],
        ["confidence_C", sum(r["confidence"] == "C" for r in R)],
        ["evaluation_found", sum(r["evaluation"] not in ("none_found", "NF") for r in R)],
        ["latest_coded_on", max(r["coded_on"] for r in R)]])
    return T


def as_csv(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def main(check=False):
    T = tables()
    stale = []
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (h, rows) in T.items():
        p = OUT / f"{name}.csv"
        text = as_csv(h, rows)
        if check:
            if not p.exists() or p.read_text(encoding="utf-8") != text:
                stale.append(p.name)
        else:
            p.write_text(text, encoding="utf-8")
    if check and stale:
        sys.exit("summary out of date: " + ", ".join(stale) + " (run python scripts/summarise.py)")
    print("summary " + ("is up to date" if check else f"written to {OUT}"))


if __name__ == "__main__":
    main(check="--check" in sys.argv)
