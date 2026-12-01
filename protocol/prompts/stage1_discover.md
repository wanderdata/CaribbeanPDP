# Stage 1: discover initiatives

Protocol version: see `protocol/codebook.yaml`. Apply these instructions identically to every unit. Read the codebook's `unit_of_observation`, `inclusion`, `exclusion` and `fields` before starting.

## Input

1. One resolved entity from `data/entities/resolved_entities.csv` (`resolution` = `resolved`).
2. The seed records for its country in `data/seed/` whose institution matches the entity.

## Task

Find every initiative that the entity runs or finances and that meets the inclusion rules, and code each one.

1. Search the entity's official site: programme pages, annual reports, budget estimates, strategic plans, press releases.
2. Search the government's budget documents and official gazette for the entity's programmes and, for role R10, for tax incentive regimes.
3. Search development bank and donor project databases (IDB, CDB, World Bank, EU) for projects that the entity executes.
4. Search the web with the entity name and terms such as "programme", "grant", "fund", "incentive", "support for MSMEs".
5. For each seed record matching the entity, confirm it under the evidence rules or note that it could not be confirmed.
6. Code each initiative found using `protocol/codebook.yaml`. Follow each field's `question` and `rule`. Use `NF` for fields searched for and not found, and `NA` for fields that do not apply.
7. Assign `confidence` (A, B or C) as defined in the codebook.

## Development banks and donors (units DON-nn)

Search donor units after all national and regional entities of the countries concerned. For each donor, search its project database and country pages for projects active from 2021 that target firms or producers in any of the 16 countries.

- If a national or regional body executes the project, it should already be recorded under that body's entity, with the donor in `funder_name`. If it is not, record it under the executing body's `entity_id` and note in the search log that it was found through the donor.
- If the donor runs the project directly, record it under the donor's `entity_id` with `level` = `external`.
- Use `country` = REG for projects that cover more than one of the 16 countries, listing the countries in `notes`.

## Output

1. One JSON object per initiative, appended as a line to `data/records/<ISO3>.jsonl`, with every field in the codebook. New records get `record_version` 1 and the next free `record_id` for the country.
2. One line in `data/search_logs/<ISO3>.csv` for the entity, with all queries, all pages consulted, the outcome and the number of records, including when nothing was found.

## Do not

- Do not estimate, impute or convert values. Record budgets as published.
- Do not record an initiative supported only by memory. Every record needs a source opened during the search.
- Do not edit or delete existing lines in `data/records/`. To correct a record, append a new version with `change_reason`.
- Do not record names or contacts of individuals.
- Do not code strategies or plans as initiatives; code their instruments.
