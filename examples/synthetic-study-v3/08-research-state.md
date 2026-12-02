# Research State — `PROJECT_SYNTHETIC_002`

> Filled from [`research-state.md`](../../templates/research-state.md). This is
> the page as rewritten at checkpoint C-5; each earlier rewrite replaced the one
> before it, and the checkpoint table in [`06-messages.md`](06-messages.md) says
> what each one recorded. Fabricated parties, times and revisions.

**Not outcome-blind.** This page records state, never authority.

| | |
|---|---|
| Updated | `2000-01-07T12:30:00Z` · revision `REV_SYNTHETIC_05` · by `ROLE_BINDING_BUILDER` |
| Question | does taking the other side of `SYNTH_FLOW_B` earn at least 6.0 u net per trade? — sealed text in `PREREG_SYNTHETIC_002` |
| Stage | `STOP` |
| Reproduce | `reproduce.py`, from this folder (`QROS-RECORD-REPRODUCE-COMMAND`) |

## Active lines

`NONE`.

## Live grants

`NONE`. `E-5` was one-shot and is `CONSUMED — E-6`.

## Live obligations

`NONE`.

## Outcome exposure

| party | target | level | since |
|---|---|---|---|
| `ROLE_BINDING_SCOUT` | `PRIMARY_SYNTHETIC_B` | `NONE` | `E-4` |
| `ROLE_BINDING_BUILDER` | `PRIMARY_SYNTHETIC_B` | `TARGET_METRIC` | `E-6` |
| `ROLE_BINDING_DELEGATE` | `PRIMARY_SYNTHETIC_B` | `TARGET_METRIC` | `E-7` |
| `ROLE_BINDING_OWNER` | `PRIMARY_SYNTHETIC_B` | `TARGET_METRIC` | `E-7` |

Monotonic; no row means `UNKNOWN`, never `NONE` (`QROS-EXPOSURE-MONOTONIC`).

## Open blockers

`NONE`. No backlog row was opened.

## Next decision

`NONE`: the project is closed (`E-9`).

## Closed lines

| line | outcome | record |
|---|---|---|
| `CANDIDATE_SYNTHETIC_A` | `not_promoted` · `CLOSED_PRE_OUTCOME` | `E-2` |
| `PRIMARY_SYNTHETIC_B` | `not_promoted` · `RUN_TO_VERDICT` | `E-8` |

The numbers behind `E-8` are in [`07-acceptance.md`](07-acceptance.md); the
register rows are in [`09-register.md`](09-register.md).
