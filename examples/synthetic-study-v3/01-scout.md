# Scout Instruction — `SCOUT_SYNTHETIC_002`

> Filled from [`scout-instruction.md`](../../templates/scout-instruction.md).
> Fabricated: the venue, the flows, the documents and the parties.

The scout ran before any project existed and wrote only to its declared
location. Its instruction and hand-back are reproduced here so that the example
reads from start to end (`QROS-SCOUT-OPTIONAL-SEARCH`).

Issued `2000-01-03T09:00:00Z` by the `OWNER` (`ROLE_BINDING_OWNER`) to the
scout session `ROLE_BINDING_SCOUT`.

---

| | |
|---|---|
| Family | `FAMILY_SYNTHETIC_FLOW` · rounds in this family so far that ended with no candidate surviving refutation: `0` |
| Question | Which mandated flows of the fabricated venue `SYNTH_VENUE` could pay a party that takes the other side, and at what plausible gross per trade? |
| Budget | one session; at most two candidates handed back |
| Reserved-sample rule | no row of any synthetic stream is read or computed on; only the fabricated documents `SOURCE_SYNTHETIC_NOTE_1` (a note on the flows) and `SOURCE_SYNTHETIC_FEES_1` (the venue's fee schedule) are read |
| Writes to | `SCOUT_AREA_SYNTHETIC`, a declared location outside every project |
| Logs | what it exposes: `SCOUT_AREA_SYNTHETIC`, exposure log |
| Hand-back, first line | names the decision the scout needs: whether to frame the candidates at S0 |

`QROS-EXPOSURE-MONOTONIC` · `QROS-SCOUT-FAMILY-STOP`.

---

## Hand-back

Received `2000-01-03T15:00:00Z`.

```
Decision needed: whether to frame CANDIDATE_SYNTHETIC_A and CANDIDATE_SYNTHETIC_B at S0.
```

| candidate | flow | plausible gross per trade | source |
|---|---|---|---|
| `CANDIDATE_SYNTHETIC_A` | `SYNTH_FLOW_A`, mandated at the open of every synthetic session | 2.0 u | `SOURCE_SYNTHETIC_NOTE_1` |
| `CANDIDATE_SYNTHETIC_B` | `SYNTH_FLOW_B`, mandated at minute 900 of every synthetic session | 20.0 u, dispersion 25.0 u | `SOURCE_SYNTHETIC_NOTE_1` |

Exposure log: no row of `SYNTH_STREAM_A` or `SYNTH_STREAM_B` was read; the two
fabricated documents above were read. Budget used: one session, two candidates.

The `DELEGATE` routed both candidates to S0 at `2000-01-03T16:00:00Z`. The
`BUILDER` framed them in [`02-frames.md`](02-frames.md).
