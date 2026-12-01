# Stage 0: resolve entities

Protocol version: see `protocol/codebook.yaml`. Apply these instructions identically to every unit.

## Input

One row of `protocol/units/entities_to_resolve.csv`: `entity_id`, `iso3`, `role_id` (defined in `protocol/units/entity_roles.csv`) and, for regional bodies, a `name_hint`.

## Task

Identify the public entity that currently fills the role in the country, or confirm the regional body's current name.

1. Search for the role in the country (for example "Jamaica investment promotion agency"). Prefer the government's official portal and the entity's own site.
2. Confirm the current official name and the official website. Agencies are often renamed or merged: check that the entity existed in 2021 or later, prefer the most recent official source (for example the gazette assigning ministerial portfolios), and record earlier or alternative names in `notes`.
3. If several entities fill one role (for example several public lenders), record each on its own line, adding a letter to the unit identifier (BRB-R05a, BRB-R05b). If one entity fills two roles (for example investment and export promotion), resolve the first unit and mark the second `same_as`, giving the first `entity_id` in `notes`.
4. If no entity fills the role, mark `none` and say in `notes` which ministry or office, if any, holds the function.
5. Record the source that confirms the name.
6. For development banks and donors (units DON-nn), confirm the institution's current name and record in `entity_url` the address of its project database or of its Caribbean country pages.

## Output

One line for `data/entities/resolved_entities.csv` with the fields `entity_id, iso3, role_id, entity_name, entity_url, resolution, source_url, resolved_on, notes`, as defined under `resolved_entity_fields` in the codebook. Use `NF` for a URL that could not be found and `NA` where the field does not apply.

## Do not

- Do not list initiatives at this stage.
- Do not guess a name from memory; every name needs a source.
