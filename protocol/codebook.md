# Codebook

Protocol version 0.2-draft (draft). Generated from `codebook.yaml` by `scripts/render_codebook.py`; do not edit by hand.

## Unit of observation

An initiative: a programme, instrument, fund, tax incentive regime or coordination initiative that a public body or a regional body runs or finances, that is aimed at firms or other producers (including farmers and fishers, cooperatives and self-employed producers), and that was active at some point between 1 January 2021 and the date of the search. A programme with distinct components counts once unless the components have their own name, budget line and lead institution.

Included:

- Run or financed by a national or subnational public body of one of the 16 countries, or by a regional body.
- Aimed at firms or producers, or at the conditions in which they operate, in one of the fields of action below.
- Active at some point in 2021 to the search date (started earlier and still running counts).
- Programmes of development banks and donors count both when a national or regional body executes them and when the development bank or donor runs them directly (for example credit lines through local banks, technical assistance facilities, grant windows for firms), provided they target firms or producers in at least one of the 16 countries.

Excluded:

- Macroeconomic, monetary or exchange-rate policy, and general taxation that does not target productive activity.
- General education, health and social transfer programmes.
- One-off events (a single fair, conference or award ceremony) not part of a programme.
- Strategies, plans and policies that have no instrument of their own; record their instruments instead.
- Initiatives run only by private firms, chambers or NGOs without public, regional, development bank or donor financing.
- General budget support, disaster relief and humanitarian assistance, and development bank or donor projects in health, education or social protection without a component aimed at firms or producers.

## Sentinels

- `NF`: Not found: searched for and not found in the sources allowed by the evidence rules.
- `NA`: Not applicable: the field does not apply to this initiative (for example a budget for a regulation).

## Record fields

### `record_id` (string, required)

Rule: Country code, a hyphen and a 4-digit sequence (for example JAM-0007; REG-0001 for regional bodies). Never reused.

### `record_version` (integer, required)

Rule: 1 for a new record. A correction adds a new line with the same record_id and version + 1 (append-only).

### `entity_id` (string, required)

Rule: The unit searched when the initiative was found, from data/entities/resolved_entities.csv.

### `protocol_version` (string, required)

### `coded_by` (string, required)

Rule: Agent and model, or the name of the human coder.

### `coded_on` (date, required)

### `change_reason` (string, optional)

Rule: Required when record_version > 1: what changed and why.

### `country` (category, required)

Question: In which country are the initiative's beneficiaries? REG for regional bodies and for programmes covering more than one of the 16 countries.

Rule: For a multi-country programme use REG and list the countries in notes.

Values: from `protocol/units/countries.csv:iso3`.

### `initiative_name` (string, required)

Question: Official name of the initiative, in the language of the source.

Rule: Use the name the lead institution uses. Put acronyms and translations in notes.

### `lead_institution` (string, required)

Question: Which entity runs (executes) the initiative?

Rule: Name the executing entity, not the parent ministry, when they differ; record the parent in notes.

### `field_of_action` (category, required)

Question: Which field of action of the framework is the initiative's main purpose?

Rule: One value only, the main purpose as described by the lead institution. A secondary field goes in notes. Use the two base categories only when the initiative's purpose is articulation or governance itself.

| Value | Meaning |
|---|---|
| `sti` | Science, technology and innovation |
| `tech_extension` | Technology extension services |
| `digital` | Digital transformation |
| `entrepreneurship` | Entrepreneurship |
| `human_capital` | Closure of gaps in human capital |
| `finance` | Business cycle financing |
| `investment_fdi` | Investment, including foreign direct investment |
| `infrastructure_public_goods` | Specific infrastructure and other public goods |
| `regulatory` | Specific regulatory agenda |
| `internationalization` | Internationalization |
| `territorial_clusters` | Base of the framework: territorial articulation and clusters |
| `governance` | Base of the framework: governance for productive development |

### `instrument_type` (category, required)

Question: What does the initiative deliver to its beneficiaries?

Rule: Main instrument only; others in notes.

| Value | Meaning |
|---|---|
| `grant_subsidy` | Grant, subsidy or matching grant |
| `credit_guarantee_equity` | Loan, credit line, guarantee or equity |
| `tax_incentive` | Tax incentive, exemption, holiday or special regime |
| `technical_assistance` | Technical assistance, extension, advisory services or training for firms |
| `facility_infrastructure` | Facility or infrastructure (park, laboratory, incubator space, testing service) |
| `information_promotion` | Information, promotion, trade missions or investment promotion |
| `regulation_standard` | Regulation, standard, certification or simplification of procedures |
| `coordination` | Coordination platform, cluster initiative or public-private council |

### `sector_target` (category, required)

Question: Is the initiative open to all sectors, or targeted at one?

Rule: Horizontal if open to all or most sectors. Otherwise the targeted sector; tourism is coded separately from trade, restaurants and hotels.

| Value | Meaning |
|---|---|
| `horizontal` | Horizontal (all or most sectors) |
| `AGR` | Agriculture, forestry and fishing |
| `MIU` | Mining and utilities (including energy) |
| `MAN` | Manufacturing (including agro-processing) |
| `CON` | Construction |
| `TOUR` | Tourism (accommodation, attractions, tour services) |
| `TRH` | Trade, restaurants and hotels other than tourism |
| `TSC` | Transport, storage and communications (including ICT) |
| `OTH` | Other services (finance, business services, creative industries, other) |

### `level` (category, required)

Question: At which level is the initiative designed and delivered?

| Value | Meaning |
|---|---|
| `regional` | Regional or subregional body |
| `national` | National government |
| `subnational` | Subnational government (for example the Tobago House of Assembly) |
| `external` | Development bank or donor, without a national or regional executing body |

### `main_funder` (category, required)

Question: Who provides most of the initiative's funding?

Rule: NF when the sources do not say. For tax incentives, domestic_public.

| Value | Meaning |
|---|---|
| `domestic_public` | Domestic public budget |
| `regional_body` | Regional body (CDB, CARICOM, OECS, Caribbean Export) |
| `dfi_donor` | Multilateral or bilateral development bank or donor (IDB, World Bank, EU, others) |
| `private` | Private |

Sentinels allowed: `NF`.

### `funder_name` (string, required)

Question: Who is the main funder?

Rule: Name of the institution, for example 'Inter-American Development Bank' or 'Government of Barbados'. NF when main_funder is NF.

Sentinels allowed: `NF`.

### `start_year` (integer, required)

Range: 1950–2026.

Sentinels allowed: `NF`.

### `status` (category, required)

Question: Was the initiative running at the date of the search?

| Value | Meaning |
|---|---|
| `active` | Running at the date of the search |
| `closed` | Ended in 2021 or later |
| `unknown` | Active in 2021 or later, current status not established |

### `budget_amount` (number, required)

Question: Annual budget of the initiative (most recent year available).

Rule: Annual amount allocated or executed, in local currency, as published. If only a multi-year total is published, record it and set budget_basis to multi_year_total. Never compute or estimate an amount.

Sentinels allowed: `NF`, `NA`.

### `budget_currency` (string, required)

Rule: ISO 4217 code (JMD, TTD, USD, XCD, ...). NF or NA when budget_amount is NF or NA.

Sentinels allowed: `NF`, `NA`.

### `budget_year` (integer, required)

Range: 2015–2027.

Sentinels allowed: `NF`, `NA`.

### `budget_basis` (category, required)

| Value | Meaning |
|---|---|
| `allocated` | Allocated or approved (budget estimates) |
| `executed` | Executed or actual |
| `multi_year_total` | Multi-year programme total |

Sentinels allowed: `NF`, `NA`.

### `budget_source` (url, required)

Rule: Source of the budget figure; NF or NA with the amount.

Sentinels allowed: `NF`, `NA`.

### `evaluation` (category, required)

Question: Has any evaluation of the initiative been published?

| Value | Meaning |
|---|---|
| `none_found` | No evaluation or monitoring report found |
| `monitoring` | Monitoring or activity report only (outputs, beneficiaries) |
| `evaluation_noncausal` | Evaluation without a causal estimate (process, satisfaction, before-after) |
| `impact_evaluation` | Impact evaluation with a comparison group or other causal design |

### `evaluation_source` (url, required)

Rule: NA when evaluation is none_found.

Sentinels allowed: `NA`.

### `source_url` (url, required)

Rule: Main source establishing that the initiative exists and its characteristics.

### `source_type` (category, required)

| Value | Meaning |
|---|---|
| `official_national` | Official site or document of the lead institution or the government (laws, gazettes, budget estimates, annual reports) |
| `official_regional` | Official site or document of a regional body |
| `dfi_donor` | Document of a development bank or donor (project documents, completion reports) |
| `secondary` | Press, academic or other secondary source |

### `source_accessed` (date, required)

### `confidence` (category, required)

| Value | Meaning |
|---|---|
| `A` | Existence and main fields confirmed by an official source (national or regional) dated 2021 or later |
| `B` | Confirmed by a development bank or donor document, or by an official source dated before 2021 with later evidence of activity |
| `C` | Secondary sources only; to be reviewed |

### `in_scope` (category, required)

| Value | Meaning |
|---|---|
| `yes` | In scope |
| `no` | Found out of scope at review; the record stays in the file and is excluded from analysis |

### `seed_match` (string, optional)

Rule: Identifier of the matching seed record (ET-nnn or CL-nnn), if the initiative was in a seed file.

### `notes` (string, optional)

Rule: Secondary field of action or instrument, parent institution, disagreements between sources, anything a reviewer needs.

## Search log fields (data/search_logs/<ISO3>.csv)

### `entity_id` (string, required)

### `searched_on` (date, required)

### `protocol_version` (string, required)

### `searched_by` (string, required)

### `queries` (string, required)

Rule: All search queries, separated by ' | '.

### `pages_consulted` (string, required)

Rule: URLs opened, separated by ' | '.

### `outcome` (category, required)

| Value | Meaning |
|---|---|
| `initiatives_found` | One or more initiatives recorded |
| `none_found` | Entity resolved, no qualifying initiative found |
| `site_unreachable` | Official site could not be reached; other sources searched |

### `n_records` (integer, required)

### `notes` (string, optional)

## Resolved entity fields (data/entities/resolved_entities.csv)

### `entity_id` (string, required)

Rule: Unit identifier; when several entities fill one role, add a letter (BRB-R05a, BRB-R05b, ...).

### `iso3` (string, required)

### `role_id` (string, required)

### `entity_name` (string, required)

Rule: Current official name, or NA when no entity fills the role.

Sentinels allowed: `NA`.

### `entity_url` (string, required)

Sentinels allowed: `NF`, `NA`.

### `resolution` (category, required)

| Value | Meaning |
|---|---|
| `resolved` | One entity fills the role |
| `same_as` | Same entity as another unit (give that entity_id in notes) |
| `none` | No entity fills this role in the country |

### `source_url` (string, required)

Sentinels allowed: `NF`.

### `resolved_on` (date, required)

### `notes` (string, optional)
