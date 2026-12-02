# S0 Frame — `<CANDIDATE_ID>`

> This template operationalizes `QROS-S0-DISCOVERY` · `QROS-S0-STRUCTURAL-PAYER` ·
> `QROS-S0-COST-ARITHMETIC-FIRST` · `QROS-S0-CLEAN-WINDOW` ·
> `QROS-S0-ANTI-REVIVAL` · `QROS-S0-POINT-IN-TIME-FIRST`.
>
> `../SPEC.md` (3.0.0) is the sole normative source. This is a form to fill; it
> defines no rule.

Written by the `BUILDER` at S0. Section 3 is complete **before any data is
read**. The `DELEGATE` decides `RESEARCH | PARK | REJECT`.

---

## 1. Mechanism

| | |
|---|---|
| Family | `<FAMILY_ID>` — the set of candidates that rest on this mechanism |
| Mechanism | `<why the effect would exist, in a few lines>` |
| Rival explanations | `<what else would produce the same observation>` |
| Kill criteria | `<what outcome ends the line>` |
| Overlap with earlier candidates | `<nearest earlier candidates and the overlap evidence>` (`QROS-S0-ANTI-REVIVAL`) |
| Point-in-time inputs | `<one line for price-only inputs; otherwise how each load-bearing input is reconstructed as known at the decision timestamp>` (`QROS-S0-POINT-IN-TIME-FIRST`) |

## 2. Payer

Who takes the other side, and why that party cannot or will not avoid paying
(`QROS-S0-STRUCTURAL-PAYER`).

| | |
|---|---|
| Payer | `<the party>` |
| Kind | one of the four admissible kinds: a risk for which the holder is compensated · a flow that is forced or mandated, at a time or price known in advance · a demand for immediacy that pays the liquidity provider · an advantage in information or speed that the `BUILDER` is able to demonstrate |
| Why it pays | `<the constraint or preference that makes it pay>` |
| Evidence for the kind | `<for an information or speed advantage: how the BUILDER demonstrates it>` |

A market assumed to misprice, set against a researcher assumed to forecast
better, is not a payer: no project opens, and the candidate can at most be
measured as exploratory work that costs nothing.

## 3. Cost arithmetic

Stated before any data is read (`QROS-S0-COST-ARITHMETIC-FIRST`).

| input | maker | taker | source |
|---|---|---|---|
| Venue | `<venue class>` | | |
| Intended size | `<size>` | | |
| Fees, round trip | `<value>` | `<value>` | `<where it comes from>` |
| Spread, round trip | `<value>` | `<value>` | `<where it comes from>` |
| Slippage, round trip | `<value>` | `<value>` | `<where it comes from>` |
| **Round-trip cost** | `<sum>` | `<sum>` | |
| Plausible gross per trade | `<value>` | | `<source of the figure>` |
| **Multiple** (gross ÷ round trip) | `<value>` | `<value>` | |
| Bar | `3` or the configured multiple | | `<configuration ref, if raised>` |

Give both columns where maker and taker execution are both possible. All values
on one scale. A gross below the bar is `REJECT`, the reason is recorded, and no
outcome data is read.

## 4. Exposed windows and the clean window

From the exposure record and the sample-reuse declarations
(`QROS-S0-CLEAN-WINDOW`).

| window | market and data stream | exposed by | record |
|---|---|---|---|
| `<start – end>` | `<market / stream>` | `<earlier candidate or round in the family>` | `<exposure record or declaration ref>` |

| | |
|---|---|
| Clean window | `<start – end>` / `NONE` |
| Or prospective plan | `<confirmation from a seal onward: what, from when>` / `NOT_APPLICABLE` |

With neither a clean window nor a prospective plan, the candidate is `PARK`.

## 5. Decision

| decision | decider | reason | reopen condition | entry |
|---|---|---|---|---|
| `RESEARCH` / `PARK` / `REJECT` | `DELEGATE` — `<party>` | `<one line>` | `<for PARK or REJECT: what would reopen it>` | `E-<N>` |

The decision is recorded in the decision log. Where a register of results
exists, a candidate rejected or parked at S0 gets a register row stating the
condition under which it may reopen (`QROS-RECORD-CLOSURE-REGISTER`).
