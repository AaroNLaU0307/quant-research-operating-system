# Messages — `PROJECT_SYNTHETIC_002`

Messages between the `BUILDER` (`ROLE_BINDING_BUILDER`) and the `DELEGATE`
(`ROLE_BINDING_DELEGATE`) that are not decisions, kept in order as sent or
received. Decisions are in [`05-decision-log.md`](05-decision-log.md).
Fabricated parties, times and revisions.

---

## The design request (`QROS-ROLE-DELEGATE`, `QROS-PRESEAL-CONTRIBUTION-RECORDED`)

**M-1** · `2000-01-05T10:00:00Z` · `BUILDER` to `DELEGATE`

> Design request for PREREG_SYNTHETIC_002: a validity check for the trade
> construction behind SYNTH_NET_MEAN_B.

**M-2** · `2000-01-05T11:00:00Z` · `DELEGATE` to `BUILDER`, persisted on receipt
(`QROS-REVIEW-PERSISTED`)

> Every trade is open when the flow arrives: its entry minute is before minute
> 900 and its exit minute after it. A trade that is not open at the flow does
> not take the other side of it.

The `BUILDER` adopted it as the preregistration's validity check and recorded the
contribution before the seal.

## Checkpoints (`QROS-RECORD-CHECKPOINT`)

At each checkpoint the `BUILDER` rewrote
[`08-research-state.md`](08-research-state.md), ran the reproduce command as it
stood at that revision, whose last steps compare the pinned numbers with their
source and check the relative links, committed, and sent the notice below. The `DELEGATE` reproduced from the
repository at the named revision.

| id | utc | revision | boundary | state page after the rewrite | decision needed |
|---|---|---|---|---|---|
| C-1 | `2000-01-05T15:30:00Z` | `REV_SYNTHETIC_01` | seal (`E-4`) | stage `S1_DESIGN_SEAL`; seal recorded | none: the `BUILDER` proceeds to S2 |
| C-2 | `2000-01-06T12:00:00Z` | `REV_SYNTHETIC_02` | S2 build | stage `S2_BUILD`; development run done, its exposure recorded; `runner.py gate --as-of E-4` green with item 8 awaiting a grant | run authorization, `DELEGATE` |
| C-3 | `2000-01-06T14:30:00Z` | `REV_SYNTHETIC_03` | run complete (`E-6`) | stage `S3_RUN`; run complete | reveal and verdict, `DELEGATE` |
| C-4 | `2000-01-07T11:00:00Z` | `REV_SYNTHETIC_04` | verdict (`E-8`) | stage `S4_VERDICT`; register rows written | closure, `DELEGATE` |
| C-5 | `2000-01-07T12:30:00Z` | `REV_SYNTHETIC_05` | stop (`E-9`) | stage `STOP` | none |

At C-1 `reproduce.py` held the seal checks and the link check only: the data,
the verdict code against the sealed rule, the manifest digests and the links. The S2 build extended it to
every step, and ran the sealed runner on the development window, sessions
1 – 2000, which needs no grant (`QROS-RUN-NO-GRANT-FOR-DEV`). Nothing needed
repair, so no change label was recorded (`QROS-S2-LIGHT-LOOP`).
