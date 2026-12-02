# Acceptance — `PRIMARY_SYNTHETIC_B` of `PREREG_SYNTHETIC_002`

The `DELEGATE`'s (`ROLE_BINDING_DELEGATE`) acceptance of the run, received by the
`BUILDER` (`ROLE_BINDING_BUILDER`) as a message at `2000-01-07T10:20:00Z` and saved
here on receipt, before the verdict entry `E-8` cites it (`QROS-REVIEW-PERSISTED`).
[`recompute.py`](recompute.py) is the `DELEGATE`'s own tool; the `BUILDER`
committed it with this file. Fabricated parties, times and revisions.

---

## Before the acceptance: the `BUILDER`'s check of its own claim

Sent with checkpoint C-3 (`QROS-VERDICT-RULE-COMPUTED`). The `BUILDER` looked for
ways the run could overstate the primary: the cost is subtracted once per trade;
the development window, sessions 1 – 2000, is not in the confirmation file; the
primary is a plain mean, with nothing chosen after the run. It found nothing to
fix or disclose.

## The acceptance, as received

Reproduced from the repository at `REV_SYNTHETIC_03`, the revision of checkpoint
C-3, never from the checkpoint message (`QROS-RECORD-CHECKPOINT`). Reproduction
first, judgement second (`QROS-ACCEPT-REPRODUCTION-FIRST`); every claim carries
one evidence class (`QROS-REVIEW-EVIDENCE-CLASSES`).

| id | claim | class | evidence |
|---|---|---|---|
| A-1 | `reproduce.py` at `REV_SYNTHETIC_03` passes every step: the data regenerate to the sealed digests, the gate is green before and at the grant, the run replays, and the sealed rule gives `not_promoted` by row 2 | `REPRODUCED` | its output, steps 1 – 10 |
| A-2 | the primary, recomputed from `data/confirmation.csv` by `recompute.py`, which does not import the runner, equals the runner's | `REPRODUCED` | the numbers below |
| A-3 | the sealed validity check ran and passed before the primary was read: the run prints its validity line first and returns no primary when the check fails | `REPRODUCED` | `runner.py run`; `runner.py::measure` |
| A-4 | the order is seal, grant, consumption written before any outcome, reveal: `E-4`, `E-5`, `E-6`, `E-7` | `REPRODUCED` | `reproduce.py`, step 4 |
| A-5 | the validity check tests what it claims: a trade that is not open at minute 900 cannot take the other side of the flow | `REASONED` | the check is mine (`06-messages.md`, M-2), so this is not an independent judgement |
| A-6 | nothing other than the primary and its two secondaries was computed on the confirmation window | `SELF-REPORTED` | the `BUILDER`'s statement at C-3; it neither passes nor blocks on its own (`QROS-REVIEW-SELF-REPORTED-NOT-BLOCKING`) |

The numbers I reproduced:

```text
SYNTH_NET_MEAN_B = 1.680390
RECOMPUTED_NET_MEAN_B = 1.680390
DIFFERENCE_B = 0.000000
N_TRADES = 2000
SD_NET_B = 25.296017
T_STAT_B = 2.970796
```

Independence of this acceptance, per dimension (`QROS-INDEP-FOUR-KINDS`):

| dimension | holds | why |
|---|---|---|
| `CONTEXT` | yes | I worked from the repository at the revision, not from the `BUILDER`'s reasoning |
| `AUTHORSHIP` | no, for the validity check | I supplied it (`06-messages.md`, M-2); yes for everything else |
| `MODEL_DIVERSITY` | not claimed | the role bindings name no model family |
| `EMPIRICAL` | no | the same synthetic sample; nothing here is replication (`QROS-INDEP-REPLICATION-REQUIRES-EMPIRICAL`) |

Outcome: `PASS` (`QROS-REVIEW-VERDICTS`). It reproduced A-1 to A-4. No external
review is called.

---

The verdict that follows is entry `E-8` of
[`05-decision-log.md`](05-decision-log.md).
