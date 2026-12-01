"""Write protocol/codebook.md from protocol/codebook.yaml (the .md is never edited by hand).

    python scripts/render_codebook.py           # write
    python scripts/render_codebook.py --check   # fail if the .md is out of date (used in CI)
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "protocol" / "codebook.yaml"
OUT = ROOT / "protocol" / "codebook.md"


def render():
    c = yaml.safe_load(SRC.read_text(encoding="utf-8"))
    L = ["# Codebook", "",
         f"Protocol version {c['protocol_version']} ({c['status']}). Generated from `codebook.yaml` by "
         "`scripts/render_codebook.py`; do not edit by hand.", "",
         "## Unit of observation", "", c["unit_of_observation"].strip(), "",
         "Included:", ""] + [f"- {x}" for x in c["inclusion"]] + ["", "Excluded:", ""] + \
        [f"- {x}" for x in c["exclusion"]] + ["", "## Sentinels", ""] + \
        [f"- `{k}`: {v}" for k, v in c["sentinels"].items()] + [""]

    def block(title, fields):
        out = [f"## {title}", ""]
        for name, s in fields.items():
            req = "required" if s.get("required") else "optional"
            out.append(f"### `{name}` ({s.get('type')}, {req})")
            out.append("")
            if s.get("question"):
                out += [f"Question: {s['question']}", ""]
            if s.get("rule"):
                out += [f"Rule: {' '.join(str(s['rule']).split())}", ""]
            if s.get("values"):
                out += ["| Value | Meaning |", "|---|---|"] + [f"| `{k}` | {v} |" for k, v in s["values"].items()] + [""]
            if s.get("values_from"):
                out += [f"Values: from `{s['values_from']}`.", ""]
            if s.get("range"):
                out += [f"Range: {s['range'][0]}–{s['range'][1]}.", ""]
            if s.get("sentinels"):
                out += ["Sentinels allowed: " + ", ".join(f"`{x}`" for x in s["sentinels"]) + ".", ""]
        return out

    L += block("Record fields", c["fields"])
    L += block("Search log fields (data/search_logs/<ISO3>.csv)", c["search_log_fields"])
    L += block("Resolved entity fields (data/entities/resolved_entities.csv)", c["resolved_entity_fields"])
    return "\n".join(L).rstrip() + "\n"


if __name__ == "__main__":
    text = render()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            raise SystemExit("protocol/codebook.md is out of date: run scripts/render_codebook.py")
        print("codebook.md is up to date")
    else:
        OUT.write_text(text, encoding="utf-8")
        print("written", OUT)
