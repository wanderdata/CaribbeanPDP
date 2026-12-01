# Seed files

Leads for stage 1, built by `scripts/build_seed.py` from two source files that are not committed. Seeds are not records: each is confirmed under the evidence rules during stage 1 (field `seed_match` in the record) or reported in the search log as not confirmed.

| File | Source | Rows | Source file SHA-256 |
|---|---|---|---|
| `et_2026_caribbean.csv` | ECLAC working file of the 2026 mapping of technology extension and related initiatives (*Panorama de las Políticas de Desarrollo Productivo en América Latina y el Caribe, 2026*, chapter II), sheet `combined_data`, file `ET_combined_beneficiaries_budget_rev.xlsx`, supplied by the author on 1 December 2026 | 93 records in 16 countries | `a27fd487ea55d5a99f6c9c3816dcd7831d5482bec37a509bc668a73e35dc9903` |
| `clusters_2026-12-01_caribbean.csv` | Export of ECLAC's platform of cluster and other productive articulation initiatives (geo.cepal.org/dp-clusters), file `Initiatives_1-12-2026.xlsx`, supplied by the author on 1 December 2026 | 14 records in 7 countries (477 in 19 countries in the full export) | `ef1cf8736634bc27836bc4d43fa365d08b86d4edd7e7b4617bc329c3f5a421ad` |

Notes on the sources:

- The technology extension file is a working file: some records are flagged "(check)" by its authors, budgets in US dollars were estimated in a separate pass and are known for 36 of the 93 Caribbean records. Budgets are kept in the seed for reference only; stage 1 records budgets as published, in local currency.
- The technology extension mapping was assisted by AI but, by its authors' account, did not apply DRIL formally (no frozen protocol with complete search records; ECLAC, 2026, chapter II, footnote 10).
- The cluster platform relies on initiatives registering themselves; its Caribbean coverage is thin. Columns with names, sex, positions and contacts of individuals are dropped.
