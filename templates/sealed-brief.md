# Sealed Brief — `<MEASUREMENT_ID>`

> This template operationalizes `QROS-MEASUREMENT-SEALED-BRIEF` ·
> `QROS-S0-COST-ARITHMETIC-FIRST` · `QROS-RUN-GATE-MECHANICAL` ·
> `QROS-VERDICT-VOCABULARY` · `QROS-ROLE-SUBAGENT-NOT-INDEPENDENT` ·
> `QROS-ROLE-SELF-CERTIFICATION`.
>
> `../SPEC.md` (3.0.0) is the sole normative source. This is a form to fill; it
> defines no rule.

A one-shot measurement run from this brief instead of within a project. The
brief is the preregistration, and its digest is its seal; that seal covers the
brief alone. The form applies only where the measurement needs no repository and
touches no lockbox or one-shot holdout (`QROS-REUSE-LOCKBOX`).

---

## 1. Eligibility

| | |
|---|---|
| Needs a repository | `NO` |
| Touches a lockbox or one-shot holdout | `NO` |
| Lane | `EXPLORATORY` / `MEASUREMENT` / `FULL` |

## 2. Parameters

Every number the measurement uses, fixed here.

| parameter | value | basis |
|---|---|---|
| `<name>` | `<value>` | `<why this value>` |

## 3. Cost arithmetic

As `QROS-S0-COST-ARITHMETIC-FIRST` states for the frame, no data is read until
the frame has stated:

- the venue;
- the round-trip cost at the size intended, made up of fees, spread and
  slippage, and given separately for maker and taker execution where both are
  possible;
- the gross return the mechanism can plausibly earn, and the source of that
  figure.

The bar is a plausible gross of at least three times the round-trip cost.

| venue | round trip (maker / taker) | plausible gross | source | multiple |
|---|---|---|---|---|
| `<venue class>` | `<value>` / `<value>` | `<value>` | `<source>` | `<value>` |

## 4. Run gate

The mechanical checks that must be green before the run
(`QROS-RUN-GATE-MECHANICAL`).

| item | check | expected |
|---|---|---|
| code identity | `<how checked>` | `<digest or "recorded in the report folder">` |
| data identity | `<how checked>` | `<digest or "recorded in the report folder">` |
| binding to this brief | `<how checked>` | `<digest of this brief>` |
| environment identity | `<how checked, where relevant>` | `<value>` |
| runner safety | `<how checked>` | `<value>` |
| replay | `<how checked, where relevant>` | `<value>` |
| outcome-access state | `<how checked>` | `<value>` |
| live one-shot grant | `<grant id>` | `LIVE` |

## 5. Verdict rule

Evaluated in order; the first row that fires is the verdict. Every outcome is a
research status (`QROS-VERDICT-VOCABULARY`).

| order | condition | research status |
|---|---|---|
| 1 | `<mechanically evaluable condition>` | `<confirmed / supported / not_promoted / falsified / active / archived / experimental / unresolved>` |
| — | the rule cannot be applied | `unresolved`, with the reason recorded |

## 6. Record

| | |
|---|---|
| Report folder | `<location>` — the record; every file in it carries a digest |
| Code and data identities not fixed above | recorded by digest in the report folder |
| Decision record | the `DELEGATE`'s log (`QROS-RECORD-DECISION-LOG-APPEND-ONLY`) |
| Register rows | `<where a register exists: written within the declared period, seven days unless configured shorter>` / `NO REGISTER` |
| Seal | `<digest of this brief>` |

Until the register rows are written, the `DELEGATE`'s log serves as the exposure
record.

## 7. Independence

| | |
|---|---|
| Builder runs as a background agent of the `DELEGATE`'s session | `YES` / `NO` |
| Standing authorization from the `OWNER` for that | `<decision-log ref>` / `NOT_APPLICABLE` |

A `BUILDER` running as a background agent of the `DELEGATE`'s session is not
independent of the `DELEGATE`. The acceptance of its work is labelled a
mechanical reproduction, and no `OWNER` gate relies on a positive result from it
until that result has been confirmed by a separate top-level session or by an
external reviewer.
