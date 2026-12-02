# Decision Log — `PROJECT_SYNTHETIC_002`

> Filled from [`decision-log.md`](../../templates/decision-log.md): one fenced
> block per entry, in the template's form. Fabricated parties and times.

Append-only (`QROS-RECORD-DECISION-LOG-APPEND-ONLY`). The `BUILDER` writes every
entry. Each `DELEGATE` decision arrived as a message and is recorded verbatim,
with its sender, as received. No `OWNER` decision was needed. The revealed
numbers are not in this log: they are in [`07-acceptance.md`](07-acceptance.md)
and [`08-research-state.md`](08-research-state.md). `runner.py` and
`reproduce.py` read these blocks by exact text.

---

```yaml
id:       E-1
utc:      "2000-01-04T11:00:00Z"
decider:
  role:   DELEGATE
  party:  ROLE_BINDING_DELEGATE
type:     delegate_decision
decision: CANDIDATE_SYNTHETIC_A is REJECT at S0 on its cost arithmetic.
evidence: 02-frames.md, CANDIDATE_SYNTHETIC_A, sections 3 and 5
gate:     S0_DECISION
verbatim:
  text: >-
    Decision: REJECT for CANDIDATE_SYNTHETIC_A at S0. Reason: a plausible
    gross of 2.0 u against a round trip of 1.0 u maker and 3.0 u taker, a
    multiple of 2.0 and 0.67, below the bar of 3; no data is read.
    Disposition: CLOSED_PRE_OUTCOME, not_promoted. Scope: this candidate
    only. No grant.
  sender:
    role:  DELEGATE
    party: ROLE_BINDING_DELEGATE
  received_utc: "2000-01-04T11:00:00Z"
  channel: DIRECT
```

```yaml
id:       E-2
utc:      "2000-01-04T11:00:00Z"
decider:
  role:   DELEGATE
  party:  ROLE_BINDING_DELEGATE
type:     disposition
decision: CANDIDATE_SYNTHETIC_A is closed before any outcome.
evidence: E-1, the verbatim message
gate:     PROMOTION_FALSIFICATION_RETIREMENT_CLOSURE
disposition:
  subject_ref:     CANDIDATE_SYNTHETIC_A
  disposition:     CLOSED_PRE_OUTCOME
  research_status: not_promoted
  reason:          REJECT at S0 on its cost arithmetic; no data was read.
```

```yaml
id:       E-3
utc:      "2000-01-04T11:30:00Z"
decider:
  role:   DELEGATE
  party:  ROLE_BINDING_DELEGATE
type:     delegate_decision
decision: CANDIDATE_SYNTHETIC_B is RESEARCH at S0.
evidence: 02-frames.md, CANDIDATE_SYNTHETIC_B
gate:     S0_DECISION
verbatim:
  text: >-
    Decision: RESEARCH for CANDIDATE_SYNTHETIC_B. Reason: an admissible
    payer, a forced flow at a known minute; a multiple of 3.33 taker; a clean
    window, sessions 2001 to 4000. CANDIDATE_SYNTHETIC_A rests on another
    flow, minute and payer and is not equivalent. Scope: S1 design of this
    candidate. No grant.
  sender:
    role:  DELEGATE
    party: ROLE_BINDING_DELEGATE
  received_utc: "2000-01-04T11:30:00Z"
  channel: DIRECT
```

```yaml
id:       E-4
utc:      "2000-01-05T15:00:00Z"
decider:
  role:   DELEGATE
  party:  ROLE_BINDING_DELEGATE
type:     seal
decision: PREREG_SYNTHETIC_002 version 1 is sealed by its digest manifest.
evidence: 04-seal-manifest.json; 06-messages.md, C-1
gate:     SEAL
seal:
  prereg_ref:        PREREG_SYNTHETIC_002 version 1
  manifest_ref:      04-seal-manifest.json
  manifest_digest:   "07181fb1fc8eca875556a7f6757057c0d4ea148d2491c6d767bf54fb0d9ecdff"
  parent_seal:       NONE
  resolvability_ref: 03-preregistration.yaml, resolvability
verbatim:
  text: >-
    Decision: seal PREREG_SYNTHETIC_002 version 1 with manifest
    04-seal-manifest.json. I reran the preregistration checks first: the
    verdict code against the sealed rule, every manifest digest, and the
    resolvability arithmetic. Scope: the seal only; it authorizes no run.
  sender:
    role:  DELEGATE
    party: ROLE_BINDING_DELEGATE
  received_utc: "2000-01-05T15:00:00Z"
  channel: DIRECT
```

```yaml
id:       E-5
utc:      "2000-01-06T14:00:00Z"
decider:
  role:   DELEGATE
  party:  ROLE_BINDING_DELEGATE
type:     grant
decision: One-shot run authorization GRANT_SYNTHETIC_002, on the green gate.
evidence: 06-messages.md, C-2
gate:     RUN_AUTHORIZATION
grant:
  mode:   ONE_SHOT
  scope:  >-
    One run of runner.py run on SAMPLE_SYNTHETIC_B_CONFIRM, computing
    PRIMARY_SYNTHETIC_B and its two secondaries once. Not authorized: any
    other statistic on that window, a second run, a change to a sealed object.
  covers:
    preregistration: PREREG_SYNTHETIC_002 version 1
    seal:            "07181fb1fc8eca875556a7f6757057c0d4ea148d2491c6d767bf54fb0d9ecdff"
    code:            the code entries of 04-seal-manifest.json under that seal
    data:            the data entries of 04-seal-manifest.json under that seal
    environment:     not relevant, standard library only
  grantee:
    role:  BUILDER
    party: ROLE_BINDING_BUILDER
  run_gate_evidence: runner.py gate --as-of E-4, items 1 to 7 PASS, item 8 awaiting this grant
verbatim:
  text: >-
    Decision: run authorization on the green gate of checkpoint C-2. Scope:
    one run of runner.py run on SAMPLE_SYNTHETIC_B_CONFIRM, the primary and
    its two secondaries computed once, nothing else on that window. Grant
    id: GRANT_SYNTHETIC_002. One-shot.
  sender:
    role:  DELEGATE
    party: ROLE_BINDING_DELEGATE
  received_utc: "2000-01-06T14:00:00Z"
  channel: DIRECT
```

```yaml
id:       E-6
utc:      "2000-01-06T14:10:00Z"
decider:
  role:   BUILDER
  party:  ROLE_BINDING_BUILDER
type:     consumption
decision: One-shot grant E-5 consumed by RUN_SYNTHETIC_002 before any outcome is read.
evidence: runner.py run
consumption:
  grant_entry: E-5
  run_ref:     RUN_SYNTHETIC_002
  written_before_outcome_access: true
  run_state:   STARTED
```

```yaml
id:       E-7
utc:      "2000-01-06T15:00:00Z"
decider:
  role:   DELEGATE
  party:  ROLE_BINDING_DELEGATE
type:     reveal
decision: PRIMARY_SYNTHETIC_B and its two secondaries are revealed to the DELEGATE and the OWNER.
evidence: 06-messages.md, C-3
gate:     STATISTICAL_REVEAL
reveal:
  reveal_to:
    - ROLE_BINDING_DELEGATE
    - ROLE_BINDING_OWNER
  reveal_scope:  PRIMARY_SYNTHETIC_B, SD_NET_B and T_STAT_B; nothing else
  result_record: 08-research-state.md at C-3, and out/confirmation.json of the run
  validity_checks_passed_ref: the run's validity line, printed before its numbers
verbatim:
  text: >-
    Decision: reveal PRIMARY_SYNTHETIC_B, SD_NET_B and T_STAT_B to the
    DELEGATE and the OWNER. Scope: those three numbers of RUN_SYNTHETIC_002.
  sender:
    role:  DELEGATE
    party: ROLE_BINDING_DELEGATE
  received_utc: "2000-01-06T15:00:00Z"
  channel: DIRECT
```

```yaml
id:       E-8
utc:      "2000-01-07T10:30:00Z"
decider:
  role:   DELEGATE
  party:  ROLE_BINDING_DELEGATE
type:     verdict
decision: PRIMARY_SYNTHETIC_B is not_promoted, RUN_TO_VERDICT, by row 2 of the sealed verdict rule.
evidence: 07-acceptance.md
gate:     S4_VERDICT
verdict:
  subject_ref:      PRIMARY_SYNTHETIC_B of PREREG_SYNTHETIC_002
  research_status:  not_promoted
  disposition:      RUN_TO_VERDICT
  verdict_rule_ref: PREREG_SYNTHETIC_002 verdict_rule
  rule_applied:     2
  reproduced:
    - what:           reproduce.py at REV_SYNTHETIC_03, every step PASS
      evidence_class: REPRODUCED
      evidence_ref:   07-acceptance.md, A-1
    - what:           the primary recomputed by recompute.py, which does not import the runner
      evidence_class: REPRODUCED
      evidence_ref:   07-acceptance.md, A-2
    - what:           the sealed validity check ran and passed before the primary was read
      evidence_class: REPRODUCED
      evidence_ref:   07-acceptance.md, A-3
    - what:           seal, grant, consumption and reveal entries in that order
      evidence_class: REPRODUCED
      evidence_ref:   07-acceptance.md, A-4
    - what:           the validity check, which the DELEGATE designed, tests what it claims
      evidence_class: REASONED
      evidence_ref:   07-acceptance.md, A-5
    - what:           nothing else was computed on the confirmation window
      evidence_class: SELF-REPORTED
      evidence_ref:   07-acceptance.md, A-6
  external_review:
    called: false
verbatim:
  text: >-
    Decision: S4 verdict for PRIMARY_SYNTHETIC_B: not_promoted,
    RUN_TO_VERDICT, by row 2 of the sealed rule. Scope: PREREG_SYNTHETIC_002.
    Reproduced as in my acceptance; no external review called.
  sender:
    role:  DELEGATE
    party: ROLE_BINDING_DELEGATE
  received_utc: "2000-01-07T10:30:00Z"
  channel: DIRECT
```

```yaml
id:       E-9
utc:      "2000-01-07T12:00:00Z"
decider:
  role:   DELEGATE
  party:  ROLE_BINDING_DELEGATE
type:     delegate_decision
decision: PROJECT_SYNTHETIC_002 is closed at STOP.
evidence: 06-messages.md, C-4; 09-register.md
gate:     PROMOTION_FALSIFICATION_RETIREMENT_CLOSURE
verbatim:
  text: >-
    Decision: closure of PROJECT_SYNTHETIC_002 at the closure checkpoint C-4.
    I ran reproduce.py at REV_SYNTHETIC_04; the register's validator, its
    step 11, passes. Scope: the project. No grant.
  sender:
    role:  DELEGATE
    party: ROLE_BINDING_DELEGATE
  received_utc: "2000-01-07T12:00:00Z"
  channel: DIRECT
```
