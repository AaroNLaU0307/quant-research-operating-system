# Register rows — `PROJECT_SYNTHETIC_002`

The fabricated adopter of this example keeps a register of results across
projects (`QROS-RECORD-CLOSURE-REGISTER`, `QROS-CONFIG-CONFIGURABLE`). Its status
field is the research status (`QROS-VERDICT-VOCABULARY`). The `BUILDER` wrote
these rows before the closure checkpoint C-4. The register's validator is step 11
of [`reproduce.py`](reproduce.py): each row's status and disposition must be the
ones its cited decision-log entry records, and a row closed or parked before any
outcome must state when it may reopen.

| object | research status | disposition | entry | reopen condition |
|---|---|---|---|---|
| `CANDIDATE_SYNTHETIC_A` | `not_promoted` | `CLOSED_PRE_OUTCOME` | `E-2` | a written `DELEGATE` decision that names what alters the arithmetic |
| `CANDIDATE_SYNTHETIC_B` | `not_promoted` | `RUN_TO_VERDICT` | `E-8` | not applicable: run to its verdict |
