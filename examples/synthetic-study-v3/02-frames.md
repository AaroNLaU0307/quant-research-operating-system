# S0 Frames — `CANDIDATE_SYNTHETIC_A` and `CANDIDATE_SYNTHETIC_B`

> Filled from [`frame.md`](../../templates/frame.md), once per candidate.
> Fabricated: the venue `SYNTH_VENUE`, its fees, the flows, the source note and
> the unit `u`, a fabricated unit of return per trade.

Written by the `BUILDER` (`ROLE_BINDING_BUILDER`) on `2000-01-04T09:00:00Z`.
Section 3 of each frame was complete before any data was read.

---

## `CANDIDATE_SYNTHETIC_A`

### 1. Mechanism

| | |
|---|---|
| Family | `FAMILY_SYNTHETIC_FLOW` — mandated flows of `SYNTH_VENUE` pay the party that takes the other side |
| Mechanism | `SYNTH_FLOW_A` must trade at the open of every synthetic session; a position opened just before and closed just after takes the other side |
| Rival explanations | the gross is spread capture that any liquidity provider earns, not payment by the flow |
| Kill criteria | a mean net return per trade at or below minus the round trip |
| Overlap with earlier candidates | none: no earlier candidate in the family (`QROS-S0-ANTI-REVIVAL`) |
| Point-in-time inputs | price-only: rows are stamped by session and minute, and no field is revised later (`QROS-S0-POINT-IN-TIME-FIRST`) |

### 2. Payer

| | |
|---|---|
| Payer | the party bound by the `SYNTH_FLOW_A` mandate |
| Kind | a flow that is forced or mandated, at a time or price known in advance |
| Why it pays | the mandate fixes the minute, so the party cannot wait for a better price |
| Evidence for the kind | not applicable: not an information or speed advantage |

### 3. Cost arithmetic

| input | maker | taker | source |
|---|---|---|---|
| Venue | `SYNTH_VENUE` (fabricated) | | |
| Intended size | one fabricated lot | | |
| Fees, round trip | 0.4 u | 1.0 u | `SOURCE_SYNTHETIC_FEES_1` (fabricated) |
| Spread, round trip | 0.4 u | 1.6 u | `SOURCE_SYNTHETIC_FEES_1` (fabricated) |
| Slippage, round trip | 0.2 u | 0.4 u | `SOURCE_SYNTHETIC_NOTE_1` (fabricated) |
| **Round-trip cost** | 1.0 u | 3.0 u | |
| Plausible gross per trade | 2.0 u | | `SOURCE_SYNTHETIC_NOTE_1` (fabricated) |
| **Multiple** (gross ÷ round trip) | 2.0 | 0.67 | |
| Bar | 3 | | |

Below the bar in both columns (`QROS-S0-COST-ARITHMETIC-FIRST`).

### 4. Exposed windows and the clean window

Not reached: the candidate is `REJECT` at section 3, and no data is read.

### 5. Decision

| decision | decider | reason | reopen condition | entry |
|---|---|---|---|---|
| `REJECT` | `DELEGATE` — `ROLE_BINDING_DELEGATE` | multiple 2.0 maker and 0.67 taker, below the bar of 3 | a written `DELEGATE` decision that names what alters the arithmetic | `E-1` |

Its register row is in [`09-register.md`](09-register.md).

---

## `CANDIDATE_SYNTHETIC_B`

### 1. Mechanism

| | |
|---|---|
| Family | `FAMILY_SYNTHETIC_FLOW` |
| Mechanism | `SYNTH_FLOW_B` must trade at minute 900 of every synthetic session, whatever the price; a position opened before that minute and closed after it takes the other side |
| Rival explanations | the gross is compensation for the risk of holding through the flow, not payment by it; the source note overstates the gross |
| Kill criteria | a mean net return per trade at or below -6.0 u, where the flow pays nothing |
| Overlap with earlier candidates | `CANDIDATE_SYNTHETIC_A`, framed at this S0: a different flow, minute and payer; the `DELEGATE` judged the two not equivalent (`E-3`) |
| Point-in-time inputs | price-only: rows are stamped by session and minute, and no field is revised later |

### 2. Payer

| | |
|---|---|
| Payer | the party bound by the `SYNTH_FLOW_B` mandate |
| Kind | a flow that is forced or mandated, at a time or price known in advance |
| Why it pays | the mandate fixes minute 900, so the party cannot wait for a better price |
| Evidence for the kind | not applicable: not an information or speed advantage |

### 3. Cost arithmetic

| input | maker | taker | source |
|---|---|---|---|
| Venue | `SYNTH_VENUE` (fabricated) | | |
| Intended size | one fabricated lot | | |
| Fees, round trip | 1.0 u | 2.0 u | `SOURCE_SYNTHETIC_FEES_1` (fabricated) |
| Spread, round trip | 1.0 u | 3.0 u | `SOURCE_SYNTHETIC_FEES_1` (fabricated) |
| Slippage, round trip | 0.5 u | 1.0 u | `SOURCE_SYNTHETIC_NOTE_1` (fabricated) |
| **Round-trip cost** | 2.5 u | 6.0 u | |
| Plausible gross per trade | 20.0 u | | `SOURCE_SYNTHETIC_NOTE_1` (fabricated) |
| **Multiple** (gross ÷ round trip) | 8.0 | 3.33 | |
| Bar | 3 | | |

At or above the bar in both columns. The preregistration seals the taker round
trip, 6.0 u, as its cost model.

### 4. Exposed windows and the clean window

| window | market and data stream | exposed by | record |
|---|---|---|---|
| none | `SYNTH_STREAM_B` | no earlier round in the family; the scout read no row | [`01-scout.md`](01-scout.md), exposure log; no sample-reuse declaration exists |

| | |
|---|---|
| Clean window | synthetic sessions 2001 – 4000 of `SYNTH_STREAM_B` |
| Or prospective plan | `NOT_APPLICABLE` |

Sessions 1 – 2000 are the development window for S2 (`QROS-S0-CLEAN-WINDOW`).

### 5. Decision

| decision | decider | reason | reopen condition | entry |
|---|---|---|---|---|
| `RESEARCH` | `DELEGATE` — `ROLE_BINDING_DELEGATE` | admissible payer; multiple 3.33 taker; a clean window | — | `E-3` |
