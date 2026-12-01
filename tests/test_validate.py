"""Tests for scripts/validate.py on synthetic data in a temporary copy of the protocol."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate.py"

GOOD = {
    "record_id": "JAM-0001", "record_version": 1, "entity_id": "JAM-R04", "protocol_version": "0.2-draft",
    "coded_by": "test", "coded_on": "2026-12-01", "country": "JAM", "initiative_name": "Example Grant Programme",
    "lead_institution": "Example Agency", "field_of_action": "entrepreneurship", "instrument_type": "grant_subsidy",
    "sector_target": "horizontal", "level": "national", "main_funder": "domestic_public", "funder_name": "Government of Jamaica", "start_year": 2019,
    "status": "active", "budget_amount": 1000000, "budget_currency": "JMD", "budget_year": 2025,
    "budget_basis": "allocated", "budget_source": "https://example.gov.jm/estimates.pdf",
    "evaluation": "none_found", "evaluation_source": "NA", "source_url": "https://example.gov.jm/grant",
    "source_type": "official_national", "source_accessed": "2026-12-01", "confidence": "A", "in_scope": "yes",
}
LOG = ("entity_id,searched_on,protocol_version,searched_by,queries,pages_consulted,outcome,n_records,notes\n"
       "JAM-R04,2026-12-01,0.2-draft,test,example query,https://example.gov.jm,initiatives_found,1,\n")


def run(tmp, records, log=LOG):
    root = tmp / "repo"
    if not root.exists():
        shutil.copytree(ROOT / "protocol", root / "protocol")
        for d in ("records", "search_logs", "entities"):
            (root / "data" / d).mkdir(parents=True)
    (root / "data" / "records" / "JAM.jsonl").write_text("\n".join(json.dumps(r) for r in records) + "\n")
    (root / "data" / "search_logs" / "JAM.csv").write_text(log)
    out = subprocess.run([sys.executable, str(SCRIPT)], env=dict(os.environ, PDP_ROOT=str(root)),
                         capture_output=True, text=True)
    return out.returncode, out.stdout


def test_good_record_passes(tmp_path):
    code, out = run(tmp_path, [GOOD])
    assert code == 0, out


@pytest.mark.parametrize("change, message", [
    ({"field_of_action": "clusters"}, "not in permitted values"),
    ({"initiative_name": ""}, "is blank"),
    ({"budget_amount": "NF"}, "budget_amount is NF but budget_currency"),
    ({"evaluation": "impact_evaluation"}, "needs an evaluation_source"),
    ({"start_year": "NA"}, "may not be NA"),
    ({"record_id": "BRB-0001"}, "must agree"),
    ({"source_url": "example.gov.jm"}, "is not a URL"),
    ({"extra_field": 1}, "unknown fields"),
])
def test_bad_records_fail(tmp_path, change, message):
    code, out = run(tmp_path, [dict(GOOD, **change)])
    assert code == 1 and message in out, out


def test_versions_need_reason_and_sequence(tmp_path):
    v2 = dict(GOOD, record_version=2)
    code, out = run(tmp_path, [GOOD, v2])
    assert code == 1 and "no change_reason" in out
    v3 = dict(GOOD, record_version=3, change_reason="x")
    code, out = run(tmp_path, [GOOD, v3])
    assert code == 1 and "follows version 1" in out
    code, out = run(tmp_path, [GOOD, dict(v2, change_reason="review: budget year corrected")])
    assert code == 0, out


def test_records_need_search_log(tmp_path):
    code, out = run(tmp_path, [GOOD], log=LOG.splitlines()[0] + "\n")
    assert code == 1 and "no search log line" in out


def test_duplicate_names_warn(tmp_path):
    code, out = run(tmp_path, [GOOD, dict(GOOD, record_id="JAM-0002", initiative_name="Example grant programme")])
    assert code == 0 and "possible duplicate" in out


def test_codebook_markdown_is_current():
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "render_codebook.py"), "--check"],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr


def test_units_grid():
    import csv
    with open(ROOT / "protocol" / "units" / "entities_to_resolve.csv") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 16 * 14 + 12 + 20
    assert len({r["entity_id"] for r in rows}) == len(rows)
