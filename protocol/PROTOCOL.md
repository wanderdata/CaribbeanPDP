# Protocol: mapping productive development policy initiatives in the Caribbean

Version 1.0 (frozen 1 December 2026, git tag `protocol-v1.0`). Changes from this point are amendments recorded in `registers/amendments.md` (section 9).

## 1. Purpose

The mapping builds an inventory of the productive development policy (PDP) initiatives that public and regional bodies in the Caribbean run or finance. It serves the report *Productive Development Policy in the Caribbean* (section 5), where the mapping is proposed, and tests whether the method works in Caribbean conditions. The inventory is meant to answer six questions:

1. In which fields of action of the PDP framework are Caribbean initiatives concentrated, by country and production type?
2. What share is designed and delivered at the regional level?
3. What is the fiscal footprint of the initiatives whose budgets are published, relative to GDP and to interest payments on public debt?
4. How many initiatives have been evaluated, and how many evaluations estimate a causal effect?
5. What part do development banks and donors play, as funders of national and regional programmes and as direct providers of support to firms, by country, field of action and funder? This is a main result of the mapping (C-010).
6. How much of this can be established from published sources at all (rates of "not found" by country and field)?

The mapping is descriptive. It records what is published, not what exists, and it does not assess whether initiatives work.

## 2. Method

The mapping follows the Deep Research on a Loop (DRIL) approach (Afonso and others, 2026), as summarised in section 5.2 of the report: an AI agent applies the same research instrument to each unit in a defined list and returns a record, with its sources, for each unit. It has four components, each kept in this repository:

| Component | Where |
|---|---|
| Instrument: codebook with questions, permitted values and coding rules | `protocol/codebook.yaml` (readable version: `protocol/codebook.md`) |
| Units: the list of cases to investigate | `protocol/units/` |
| Evidence rules: source priority, citation, disagreement | Section 6 below |
| Quality control: missing data, search records, corrections | Sections 7 and 8 below; `scripts/validate.py` |

The protocol is designed once, frozen, and then executed unit by unit with the same instructions (`protocol/prompts/`). This protocol was drafted from the description of DRIL in the report and in ECLAC (2026, chapter II, footnote 10). It should be checked against Afonso and others (2026) before it is frozen.

## 3. Scope

Countries: the 16 Caribbean countries grouped by production type in section 3.1 of the report (`protocol/units/countries.csv`), plus regional bodies. ECLAC associate members (non-sovereign territories) are excluded, as in the productivity analysis of the report.

| Production type | Countries |
|---|---|
| Resource and energy economies | Guyana, Suriname, Trinidad and Tobago |
| Tourism and services economies | The Bahamas, Barbados, Saint Lucia, Saint Vincent and the Grenadines, Antigua and Barbuda, Dominica, Grenada, Saint Kitts and Nevis |
| Mixed economies | Jamaica, Belize |
| Other Caribbean economies | Dominican Republic, Haiti, Cuba |

Period: initiatives active at some point between 1 January 2021 and the date of the search.

Unit of observation and inclusion and exclusion rules: see `protocol/codebook.yaml` (`unit_of_observation`, `inclusion`, `exclusion`).

## 4. Units searched

The search is organised by public entity, because initiatives are found through the institutions that run them. `protocol/units/entity_roles.csv` defines 14 institutional roles (for example R02, investment promotion agency; R10, fiscal incentives authority). `protocol/units/entities_to_resolve.csv` crosses the 16 countries with the 14 roles (224 units), and adds 12 regional bodies and 20 development banks and donors (units `DON-nn`), for 256 units. Donors are searched once each, across all 16 countries, in their project databases and country pages; a programme they fund through a national body is recorded once, under the national entity, with the donor in `funder_name`. Regional body and donor names in that file are from memory and are verified in stage 0.

## 5. Stages

| Stage | Input | Output | Instructions |
|---|---|---|---|
| 0. Resolve entities | `protocol/units/entities_to_resolve.csv` | `data/entities/resolved_entities.csv`: the current entity filling each role, or `none` / `same_as` | `protocol/prompts/stage0_resolve_entities.md` |
| 1. Discover initiatives | Each resolved entity, plus seed records for its country | `data/records/<ISO3>.jsonl` (one line per record version) and `data/search_logs/<ISO3>.csv` (one line per entity searched) | `protocol/prompts/stage1_discover.md` |
| 2. Characterise initiatives | Stage 1 records | Further fields (beneficiaries, targeting, delivery, governance) | Not part of the pilot; to be designed after stage 1 |
| QC. Review | Records and logs | `data/review/` decisions; corrected record versions | `protocol/prompts/qc_review.md` |

Seed records (`data/seed/`) come from two existing databases: ECLAC's 2026 mapping of technology extension initiatives (93 Caribbean records) and ECLAC's platform of cluster and other productive articulation initiatives (14 Caribbean records, 1 December 2026). Seeds are leads, not records: each must be confirmed under the evidence rules and recorded with `seed_match`, or reported in the search log as not confirmed.

## 6. Evidence rules

Source priority, from highest to lowest:

1. Official documents and sites of the lead institution or the government: laws and regulations, official gazettes, budget estimates and appropriation acts, annual reports, programme pages.
2. Official documents and sites of regional bodies.
3. Documents of development banks and donors: project documents, loan agreements, completion reports, evaluations.
4. Secondary sources: press, academic papers, consultancy reports, private-sector bodies.

Rules:

- Every record has a `source_url` and a `source_accessed` date. A budget figure has its own `budget_source`; an evaluation its own `evaluation_source`.
- Secondary sources may be used to discover an initiative. A record supported only by secondary sources gets confidence C and is reviewed.
- When sources disagree, use the higher source in the priority list, then the more recent; record the disagreement and both values in `notes`.
- Never estimate, impute or convert a value. Budgets are recorded as published, in local currency; conversion happens in analysis, not in coding.
- A field that was searched for and not found is coded `NF`. A field that does not apply is coded `NA`. A blank is an error.
- Names are recorded in the language of the source.
- Sources in English, Spanish, French, Dutch and Haitian Creole are all admissible.

## 7. Search record

Every entity searched gets one line in `data/search_logs/<ISO3>.csv`, including entities where nothing was found, with the queries run, the pages consulted, the outcome and the number of records produced. An entity whose official site could not be reached is logged as `site_unreachable`, with the other sources consulted. The search log is what allows "not found" to be reported as a result.

## 8. Quality control and corrections

1. Automatic checks (`scripts/validate.py`, run in CI on every push): required fields, permitted values, sentinels, date and year ranges, record identifiers, a search log line for every entity that produced records, and possible duplicates within a country.
2. Append-only records: records are never edited or deleted. A correction is a new line with the same `record_id`, `record_version` + 1 and a `change_reason`. CI rejects commits that alter or delete existing lines in `data/records/`.
3. Human review by the author: all confidence C records; all records with a budget; and a random 10% of the remaining records in each country (seeded draw, recorded in `data/review/`). Review decisions (confirm, correct, reject) are recorded with the reviewer and date.
4. Reporting: the pilot reports, by country and field of action, the number of initiatives found, the share with each field `NF`, and the share of entities with `site_unreachable`. The inventory is not presented as a census.

## 9. Freezing and amendments

The protocol (this file, `codebook.yaml`, `units/`, `prompts/`) is frozen by tagging the commit `protocol-v1.0` once the author approves it, and before stage 1 begins. Stage 0 may run on the draft, because it only resolves entity names; its results are reviewed before freezing.

After freezing, any change to the protocol is an amendment: a dated entry in `registers/amendments.md` stating what changed, why, which records it affects, and whether those records are recoded. Each record carries the `protocol_version` under which it was coded.

## 10. Data protection

The repository holds no personal data. The cluster platform export contains names and contacts of individuals; only initiative-level columns are kept in the seed file. Contacts named in sources are not recorded.

## References

Afonso and others (2026). Deep Research on a Loop (DRIL). Cited in the report; to be checked against the source before freezing.

ECLAC (2026). *Panorama de las Políticas de Desarrollo Productivo en América Latina y el Caribe, 2026*, chapter II: Extensionismo tecnológico y talento humano para la transformación productiva y el empleo.

Salazar-Xirinachs, J. M. and M. Llinás (2023). The ten fields of action of the PDP framework, as in figure 1 of the report.

Wander, P. and Carrillo (2026). DRIL exercises on supplier development and tax expenditures (Barbados, Jamaica, Trinidad and Tobago). Cited in the report.
