# Research log

Newest first.

## 2026-12-01 — Session 3: protocol frozen; stage 1 begins

Prompt (author): "ok go ahead", after reviewing the stage 0 results.

Done: protocol set to version 1.0 and tagged `protocol-v1.0` (C-012); codebook regenerated; Q-04 and Q-07 partly answered; Q-08 opened on ministry names that may be outdated. The workspace could not push the tag (the GitHub proxy refuses tag pushes and ref creation), so the freeze is the commit 4b59449 (4b594496b8f9282b2182039032a297597c8881af); the author is asked to create the tag on that commit (Q-09). Stage 1 starts with Barbados (resource and energy group order), using `protocol/prompts/stage1_discover.md`.

---

## 2026-12-01 — Session 2: donor programmes in scope; stage 0 for Barbados

Prompt (author): include donor programmes, also as a main result of the analysis; get started.

Done:
- Protocol 0.2-draft (C-010): development bank and donor programmes in scope whether executed nationally, regionally or by the donor itself; level `external`, field `funder_name`, country REG for multi-country programmes; 20 donor units; stage instructions updated.
- Stage 0 run for Barbados as a check of the instructions (C-011): 14 roles resolved to 20 entity lines (several lenders for R05, three tourism bodies for R07, two fiscal bodies for R10), two `same_as`, one `none`.
- Validator caught an inconsistency in the codebook (entity_name had no NA sentinel); fixed.

Findings: ministry names in Barbados changed during 2025-2026 (the gazette of 2 April 2026 is the most recent official assignment found); the Barbados Tourism Product Authority was dissolved in 2025; several productive programmes found while resolving entities are donor-financed (Energy Smart Fund: IDB loan and EU grant; Enhanced Credit Guarantee Fund: IDB; National Tourism Program: IDB; CDB support for SME equity listing), which bears on protocol question 5.

Open: BRB-R14 resolution rests on memory (no local government); BRB-R05c rests on a press source.

Guyana (same session): 14 roles resolved to 20 entity lines. No national STI agency found (the public research institute IAST and an Industry and Innovation Unit in the Office of the Prime Minister are recorded); the Guyana Development Bank was created by an act of 2026. Donor leads for stage 1: IDB (national quality infrastructure and export promotion project with GO-Invest and GNBS; micro-enterprise accelerator with SBB), UNDP (In Motion pilot with MTIC), Compete Caribbean (grant to GTA and the tourism association), Norway (micro and small enterprise project executed by SBB), World Bank (Caribbean Efficient and Green Buildings project, GEA), IICA, EMBRAPA and Brazil (agricultural STI hub, 2026). Entities resting on secondary sources: GUY-R04b, GUY-R08b.

Suriname (same session): 11 of 14 roles resolved to 17 entity lines; SUR-R10 (fiscal incentives), SUR-R12 (energy) and SUR-R14 (subnational) remain to resolve: the searches run did not return an official source, and the protocol does not allow names from memory. EZOTI covers the roles of MSME agency, STI and digital transformation (no separate agencies found). Donor leads: IDB (Foreign Investment and Export Promotion Program with SITA, SU-L1056; Agricultural Competitiveness Program with LVV; Financing Program for Productive and Sustainable Development, SU-L1069; SU-T1209 for MSMEs, 2025), CDB (MSME export readiness), UNDP (SHTTC tourism training), Joint SDG Fund (collateral support facility for pineapple farmers, 2025), Caribbean Development Fund (with EZOTI), UNIDO (programme for country partnership requested November 2025), the Netherlands (additional EUR 5 million for the PKF).

Suriname, completed (same session): SUR-R10 resolved to the Ministry of Finance and Planning (Investeringswet 2001) and the tax administration; SUR-R12 to the energy directorate of the Ministry of Natural Resources and the Energy Authority; SUR-R14 to `none` after a search that found no district-level productive programme.

Trinidad and Tobago (same session): 14 roles resolved to 21 entity lines, two `same_as`. This completes the resource and energy group. The government formed in May 2025 merged tourism into the Ministry of Trade, Investment and Tourism; investment, export and creative-industry promotion were merged into Global Trinidad and Tobago in April 2025, although the 2027 budget guide still lists exporTT among the ministry's agencies (to check in stage 1). The Tobago House of Assembly runs its own grant, loan and loan-guarantee programmes and a tourism agency, so R14 applies. Donor leads: CAF (USD 35 million to Eximbank for SME credit), CDB (USD 10 million fourth line of credit to Development Finance Limited, March 2026), IDB (digital transformation loan 5841/OC-TT and technical cooperation TT-T1188 on AI adoption by firms; TT-T1164 for a Tobago Development Bank), UNDP (AI policy and the earlier TT Digital project), ILO (skills reports with NIHERST, 2026). Entities resting on secondary sources or with unverified status: TTO-R05c (ownership of DFL), TTO-R08b (CARIRI).

The Bahamas (same session): 14 roles resolved to 19 entity lines, one `same_as`, R14 `none`. The allocation of portfolios after the May 2026 election created a Ministry of Innovation and National Development (ICT) and a Ministry of Energy, Utilities and Aviation, and separated tourism from investments; the Bahamas Investment Authority sits in the Office of the Prime Minister. Export promotion is run by the Bahamas Trade Commission (platform launched 2026). Donor leads: IDB (USD 30 million blue economy loan with a USD 17.7 million SME component; digital innovation grants executed with the SBDC and BDB; BH-T1138 National Export Strategy; energy loans), CAF (USD 100 million energy reform loan, 2025), Afreximbank (USD 30 million facility for the BDB), EU EDF (quality policy forum with BBSQ, 2023), UN Tourism and UNDP (Sustainable Island Challenge, 2026); private co-funding from Royal Caribbean Group through the SBDC. Open: BBSQ's parent ministry differs across sources.

Saint Lucia (same session): 14 roles resolved to 18 entity lines, two `same_as`, R14 `none`. After the December 2025 election commerce was merged into the tourism ministry, which now holds Invest Saint Lucia, Export Saint Lucia and the SEDU/SBDC. No STI agency found; the Energy, Science and Technology Unit is recorded. Donor leads: CDB (MSME post-COVID project with the SBDC and SLDB), World Bank (OECS Skills and Innovation Project, Caribbean efficient buildings, renewable energy facility), EU (grants of up to EUR 100,000 to exporters via Export Saint Lucia), GEF/UNIDO with CCREEE (renewable energy, 2026), Multilateral Fund (refrigeration energy efficiency), ILO/India-UN fund (hospitality training centre), UN Women joint programme on finance for underserved groups. Entity resting on a secondary source: LCA-R13a (NSDC).

Saint Vincent and the Grenadines (same session): 14 roles resolved to 18 entity lines, four `same_as`, R05 and R14 `none`. The government formed in December 2025 created separate ministries of fisheries and of education with innovation and digital transformation, and moved energy to the health ministry. There is no public development bank; a CDB release (2026) refers to preparations for a National Development Bank. Donor leads: CDB (CED strategic plan; Invest SVG strategic plan; TVET), OAS (UOCCI climate entrepreneurship project with the CED), World Bank (OECS MSME Guarantee Facility; Caribbean Digital Transformation Project; CRREIIF USD 6.66 million), EU/UK through CDB (SEEC solar programme), Caribbean Export (direct assistance grants).

Antigua and Barbuda (same session): 14 roles resolved to 16 entity lines, three `same_as`, R14 `none`. The ministerial titles rest on the CIA list of leaders and press reports; no official allocation instrument after the April 2026 election was found, so the names are to be confirmed in stage 1. The Investment Authority covers investment promotion, facilitation and small enterprise development. Donor leads: IDB (RG-T4868 sustainable and inclusive financing, 2026), World Bank (OECS MSME Guarantee Facility), UN Women joint programme, CTCN/NREL (energy workforce), CAF (membership declared at SIDS4).

Dominica (same session): 14 roles resolved to 18 entity lines, three `same_as`, R08 and R14 `none`. Ministry names from the official cabinet page. Export promotion resolves to DEXIA (Compete Caribbean counterpart); the Invest Dominica Authority recommends fiscal incentives to Cabinet. Donor leads: Compete Caribbean (RG-T3325 investment strategy; RG-T3519 cluster development with DEXIA), CDB (MSME agro-business support with the OECS Competitive Business Unit and DYBT), EIB (AID Bank credit line), OAS and Commonwealth Youth Programme (DYBT), Global Affairs Canada (TVET), UNCTAD (creative services training), CREAD (MSME training).

Grenada (same session): 14 roles resolved to 17 entity lines, two `same_as`, R08 and R14 `none`. The cabinet page used is undated and a general election was held on 5 November 2026 (press), so ministry titles must be confirmed. GIDC covers investment promotion, incentives and, through its Business Development Centre, MSME support. Donor leads: CDB (CARTFund nutmeg pericarp project), World Bank (Caribbean Digital Transformation Project grants office; CRREIIF), Global Affairs Canada (hospitality apprenticeships with GNTA), UN Women (WMSME training, 2026), Catalyst+ with GIDC (project packaging).

Saint Kitts and Nevis (same session): 14 roles resolved to 17 entity lines, two `same_as`, R08 `none`. R14 applies: the Nevis Island Administration runs its own investment agency (NIPA), small enterprise unit and small business lending. The federal portfolio list found dates from August 2022; titles to be confirmed. The CBI Unit runs a micro and small business grant (EC$10,000) financed from citizenship revenue. Donor leads: CDF (USD 3 million SME line to the Development Bank), EIB (credit line to the Development Bank), CDB (quality infrastructure for agro-processors; medium-term development strategy grant), IDB (RG-T4859 NCEMA), City of Hamburg (skills partnership, 2026). The IMF (2026) flags contingent liabilities from the Development Bank.

This completes the tourism and services group (8 countries).

Jamaica (same session): 14 roles resolved to 17 entity lines, one `same_as`, R14 `none`. Ministry names from the OPM list effective 17 September 2025; science and technology and digital transformation sit with ministers without portfolio in the OPM. Hurricane Melissa (October 2025) prompted an MSME Restoration Grant Programme (MIIC, 2026). Donor leads: IDB and EU (DBJ BIGEE programme, USD 25 million loan and USD 8.2 million grant; MSME roadshow), UNIDO with Japan (agro-industrial technology transfer at the JBDC, 2026), OAS and EU (MSME support, 2026). The tourism linkages network (TEF) is under review after reports that it underperformed.

Belize (same session): 14 roles resolved to 17 entity lines, four `same_as`, R14 `none`. Ministry names from the cabinet adjustments effective 17 November 2025. BELTRAIDE covers investment, export, SBDC and training departments. Donor leads: IDB and EU (Trade and Investment Facilitation Program BL-L1040, EU EUR 2 million; IDB Group country strategy 2026-2030; BL-T1131 green TVET), Millennium Challenge Corporation (MCA-Belize compact, TVET and an NTA), CDB through UKCIF (entrepreneurial development, 2025), World Bank (energy). Open: the fiscal incentives authority rests on a partner list only.

This completes the mixed group.

Dominican Republic (same session, Spanish sources): 14 roles resolved to 17 entity lines, two `same_as`, R14 `none`. Many official sources (memorias institucionales 2025, presidencia.gob.do). Promipyme is both MSME agency and public microlender; Proindustria supports manufacturing; the free zone council (CNZFE) administers the main incentive regime. Donor leads: IDB and JICA (Energy Efficiency Programme, loans 4962/OC-DR and DO-P5), UNDP (ICT FDI attraction plan 2026-2036), Balearic government (tourism training with INFOTEP).

Haiti (same session, French and English sources): 14 roles resolved to 16 entity lines, R08, R09, R12 and R14 `none`. Most sources are press reports (HaitiLibre) and donor documents; official government sites were not reached. The investment agency (CFI) leads an IDB-supported single investment window; the Fonds de Développement Industriel will manage a World Bank-financed MSME credit line and partial guarantee with Desjardins support; the central bank runs Booster PME III; a business support centre in the north is being set up with the ILO. Donor leads: World Bank, IDB, IFAD, ILO, France, Desjardins. Several `none` results reflect the sources available rather than a confirmed absence.

Cuba (same session, Spanish sources): 14 roles resolved to 16 entity lines, one `same_as`. On 30 July 2026 the National Assembly approved a reorganisation of the central administration into 20 ministries plus the central bank (press; Gaceta not opened), merging MEP and finance, MINCEX and domestic trade, CITMA's science functions into higher education, and agriculture with food industry, and abolishing the 'instituto' category. Entities are named under the new structure with predecessors in the notes; implementation is gradual. Donor leads: EU with UNDP and French cooperation (NAE project, calls for MSMEs, cooperatives and local development projects in agri-food, renewable energy, ICT and creative industries, 2025-2026), JICA (MSME advisory project, completed April 2026), UNDP (Crece microcredit), AECID and others (energy efficiency joint programme).

This completes the 16 countries (stage 0 national units). Remaining: REG-01..12, DON-01..20.

Regional bodies and donors (same session): all 12 regional and 20 donor units resolved, each with the database or pages stage 1 will search. Two status changes bear on the analysis: USAID ceased operations on 1 July 2025 and its remaining programmes passed to the State Department (the Haiti mission closed; the Inter-American Foundation was dismantled), so US-funded initiatives must be coded with their termination status where relevant; and Cuba's government reorganisation (above). Compete Caribbean continues as Compete Caribbean+ (IDB trust fund, Canada CAD 5 million 2024-2029) with cluster and public-sector calls in 2026. TaiwanICDF is active only in the five states that recognise Taiwan; China's assistance is mostly infrastructure. KfW presence and FAO productive programmes were not confirmed from sources opened.

Stage 0 complete: 256 units, 320 entity lines. Next: author's review of the entity list, then freeze protocol v1.0.

---

## 2026-12-01 — Session 1: protocol draft

Prompt (author): after finding that the counts of cluster initiatives and STI instruments in the draft report could not be traced to their cited sources, run a pilot of the DRIL mapping proposed in section 5 of the report, covering every Caribbean country in the report's production-type groups; first set the minimum variables per initiative, then draft a codebook and all the elements needed to follow the DRIL method, in a new repository so that everything is traceable.

Done:
- Repository created (private, C-009). Protocol draft 0.1: purpose, scope, stages, evidence rules, search records, quality control, freezing and amendments (`protocol/PROTOCOL.md`).
- Codebook (`protocol/codebook.yaml`, rendered to `codebook.md`): unit of observation, inclusion and exclusion rules, 12 substantive fields, administrative fields, search-log and entity fields, sentinels NF and NA (C-002 to C-005).
- Units: 16 countries with production types, 14 institutional roles, 236 units to resolve (C-006).
- Instructions for stage 0, stage 1 and review (`protocol/prompts/`).
- Seeds: 93 Caribbean records from ECLAC's 2026 technology extension mapping, 14 from the cluster platform export of 1 December 2026, personal columns dropped (C-007).
- Validator, codebook renderer, review sampler, tests on synthetic records, CI with an append-only check on records (C-008).

Findings that bear on the report: the cluster platform export of 1 December 2026 lists 477 initiatives in 19 countries, 14 of them Caribbean (Dominican Republic 5, Grenada 3, Dominica 2, Cuba, Guyana, Suriname and Saint Vincent and the Grenadines 1 each); the draft report's counts (712 in 20 countries; Belize 3, The Bahamas 2, Jamaica 1) are not in it. The STI instrument counts by country in the draft are not in ECLAC (2025, chapter II); table II.12 there records policy objectives, not counts.

What failed: the cluster export stores "NaN" in numeric cells, which openpyxl and pandas' calamine reader reject; the seed builder reads raw rows with python-calamine.

Next: author's review of the protocol and codebook; stage 0 can run on the draft.
