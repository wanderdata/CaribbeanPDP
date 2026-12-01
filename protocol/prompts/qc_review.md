# Quality control: review of records

Reviewer: the author (or a reviewer the author names). An agent may prepare the review sample and the checks, but review decisions are the reviewer's.

## Sample

Review, for each country:

1. Every record with `confidence` C.
2. Every record with a `budget_amount` other than NF or NA.
3. A random 10% of the remaining records (at least one), drawn with `scripts/draw_review_sample.py` and the seed recorded in `data/review/sample_<date>.csv`.

## For each record

1. Open `source_url` and check that the initiative exists, is in scope and was active in 2021 or later.
2. Check `field_of_action`, `instrument_type`, `sector_target` and `level` against the codebook rules.
3. Open `budget_source` and `evaluation_source` when present and check the values as recorded.
4. Record the decision in `data/review/decisions.csv`: `record_id, record_version, reviewer, reviewed_on, decision (confirm / correct / reject), fields_changed, comment`.
5. For `correct` and `reject`, append a new record version with `change_reason` citing the review. A rejected record gets `in_scope` = `no`; it stays in the file and is excluded from analysis.

## Report

Error rate by field and country in the reviewed sample, recorded in `registers/research_log.md`.
