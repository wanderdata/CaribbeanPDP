# Working conventions for this repository

DRIL mapping of productive development policy initiatives in the Caribbean. Author: Paul Wander (ECLAC). Read `README.md` and `protocol/PROTOCOL.md` first.

- Commits are authored as `Paul Wander <pjwander@gmail.com>`.
- Follow the protocol. Before the tag `protocol-v1.0` exists, the protocol is a draft and may be edited, with a decision entry. After it, any change to `protocol/` needs an entry in `registers/amendments.md` in the same commit.
- `protocol/codebook.yaml` is the source of truth; regenerate `protocol/codebook.md` with `scripts/render_codebook.py`, never edit it by hand.
- Records in `data/records/` are append-only. Correct by appending a new version with `change_reason`.
- Every value in a record comes from a source opened during the search; nothing from memory, nothing estimated or converted. Use `NF` and `NA` as the codebook defines them.
- Every entity searched gets a search log line, including when nothing is found.
- No personal data: no names, contacts or positions of individuals. Source files (`*.xlsx`, `raw/`) are not committed.
- Every session gets a dated entry in `registers/research_log.md` (newest first); every choice of scope, definition or method gets a numbered entry in `registers/decision_log.md` (C-001, ...); unresolved issues go in `registers/open_questions.md` (Q-01, ...).
- Before pushing: `python -m pytest -q tests`, `python scripts/render_codebook.py --check`, `python scripts/validate.py`. Watch the CI run to completion.
- Write in plain, precise English, as in the report: no hype, no stock devices.
