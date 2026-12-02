# Adopting QROS

How to run a project under QROS v3 with nothing beyond a filesystem, version
control, and whatever agents or people already do the work.

Explanatory. [SPEC.md](../SPEC.md) (v3.0.0) is the only normative source; where
this document, a template or a schema differs from it, the specification
governs (`QROS-AUTHORITY-STALE-LOCAL-DOCS`). The worked example predates v2;
read any v1 field it carries through Appendix B of the specification.

There are **no conformance levels, tiers or profiles**
(`QROS-CONFORMANCE-SELF-DECLARED`). Rules scale at their own site:
`QROS-LIFECYCLE-PROPORTIONALITY` applies the full lifecycle only to
preregistered `FULL` work; ordinary engineering needs only good practice.

---

## 1. Name the roles

Three roles. Bind each to a concrete party and record the binding
(`QROS-ROLE-VENDOR-BINDING-IS-CONFIG`).

| Role | What it does | Constraint |
|---|---|---|
| `OWNER` | holds the retained gates; may take back any delegated decision; adopts changes to the operating model | **must be human** (`QROS-ROLE-OWNER`) |
| `DELEGATE` | decides delegated gates; accepts by reproduction; routes; designs on request | optional; may be an AI in its own session; MUST NOT build, MUST NOT write in a project's repository or records, and MUST NOT set a research agenda (`QROS-ROLE-DELEGATE`); may hand mechanical work to subagents (`QROS-ROLE-DELEGATE-MECHANICAL-WORK`) |
| `BUILDER` | designs, implements, tests, runs authorized work, keeps the records | exactly one active per project (`QROS-ROLE-SINGLE-ACTIVE-BUILDER`) |

Three rules are easy to breach by accident:

- **No party certifies its own material contribution**
  (`QROS-ROLE-SELF-CERTIFICATION`). Where the `DELEGATE` designed an element, its
  acceptance of that element is `REASONED`, never independent.
- **A spawned agent is not independent of its spawner**
  (`QROS-ROLE-SUBAGENT-NOT-INDEPENDENT`). Spawned agents are fine for gathering
  evidence; their output is the spawner's claim until reproduced.
- **Two sessions of one model family are not model diversity**
  (`QROS-ROLE-SAME-FAMILY-LIMIT`). They separate context and authorship. The
  substitutes are reproduction-first acceptance and a sealed, computed verdict
  rule — not a second opinion from the same family.

## 2. The minimal kit

Four things, all plain files in the repository:

| Artifact | Rule | Template |
|---|---|---|
| Current state — one screen (about 60 lines as a guide): question, stage, active lines, live grants or `NONE`, dated obligations, exposure, open blockers, next decision and its holder | **rewritten** at each checkpoint, never appended (`QROS-STATE-CURRENT-ARTIFACT`) | [`research-state.md`](../templates/research-state.md) |
| Decision log — grants, consumption, seals, reveals, verdicts, methodology changes, `DELEGATE` and `OWNER` decisions | **append-only**; `id · UTC · decider · decision · evidence pointer` (`QROS-RECORD-DECISION-LOG-APPEND-ONLY`) | [`decision-log.md`](../templates/decision-log.md) |
| Reproduce command — one command that re-derives the checkpoint evidence | kept runnable (`QROS-RECORD-REPRODUCE-COMMAND`) | — |
| Preregistration, written at S1 for `FULL` work | sealed before exposure (`QROS-PREREG-SEAL-BEFORE-EXPOSURE`) | [`preregistration.yaml`](../templates/preregistration.yaml) |

When the first blocker or backlog row appears, add one blocker artifact; rows
are closed, never deleted (`QROS-STATE-BLOCKER-ARTIFACT`,
[`backlog.md`](../templates/backlog.md)).

Current state and history have opposite mutation rules and are never merged
(`QROS-RECORD-CURRENT-VS-HISTORICAL`): an artifact attempting both loses the
first to clutter and the second to revision. Derived facts — counts, statuses —
are generated or pointed to, never hand-copied (`QROS-RECORD-DERIVED-NOT-COPIED`).

The current-state artifact is **not** outcome-blind (`QROS-STATE-NOT-BLIND`),
and neither is the repository (`QROS-BLIND-REPO-NOT-BLIND`). A party that must
stay blind gets a bundle (section 6), not access.

Transcripts are not durable state (`QROS-RECORD-DURABLE-NOT-TRANSCRIPT`). Where
one stage feeds another, name the file in advance and verify it exists.

## 3. Checkpoint

At each seal, completed run, verdict and stop — and whenever the `BUILDER`
chooses — `QROS-RECORD-CHECKPOINT`: rewrite the current state, regenerate
derived facts, run the reproduce command and a link check, commit, and notify
the `DELEGATE` (or `OWNER`) with the checkpoint id and revision. The receiver
reproduces from the repository at that revision, never from the message. The
revision and the decision entry are the evidence; there is no completion token.

## 4. Preregister and seal (S1)

For `FULL` work, the preregistration states what `QROS-PREREG-CONTENT` lists.
Four pre-seal checks each catch a defect that is invisible later:

- **Resolvability** (`QROS-PREREG-RESOLVABILITY`) — show the admissible sample
  and the minimum detectable effect against the smallest effect of interest.
  For a return-stream claim, precision is set by calendar span: t equals the
  annualized Sharpe ratio times the square root of the years, whatever the bar
  frequency or instrument count. A design that can only return `unresolved` is
  redesigned or stopped, not run.
- **Enforced data rules** (`QROS-PREREG-ENFORCED-DATA-RULES`) — every window,
  terminal-period, universe and missing-data rule the runner can check is
  checked in its code. Prose does not control a run.
- **Validity checks** (`QROS-PREREG-VALIDITY-CHECKS`) — each instrument has a
  check that must pass before the primary result is read.
- **Kill reachability and scale** (`QROS-PREREG-KILL-REACHABILITY`,
  `QROS-PREREG-METRIC-SCALE-CONSISTENCY`) — every kill criterion is reachable by
  a plausible outcome, on one declared scale.

The preregistration also carries the **verdict rule** that maps primary results
mechanically to a verdict (`QROS-PREREG-VERDICT-RULE`). Rerun the validators and
the resolvability check after any amendment
(`QROS-PREREG-RECHECK-AFTER-AMENDMENT`). A seal is a digest manifest over the
preregistration and the code and data identities under test, with SHA-256 or
stronger digests; the validators run first, and the `DELEGATE` reproduces their
result and then seals (`QROS-PREREG-SEAL-BEFORE-EXPOSURE`). It records its
parent seal (`QROS-PREREG-LINEAGE`). The worked example's
[`02-seal.json`](../examples/synthetic-study/02-seal.json) shows a one-line
method.

## 5. Run, accept, decide

- **Grant.** A seal is not authorization (`QROS-RUN-SEAL-NOT-AUTHORIZATION`). A
  grant is recorded before the run, names the identities it covers, and says
  one-shot or standing. A one-shot grant is consumed write-ahead, including by a
  crashed run (`QROS-RUN-ONE-SHOT-WRITE-AHEAD`). Development and synthetic runs
  need none (`QROS-RUN-NO-GRANT-FOR-DEV`).
- **Run gate.** Mechanical, fail-closed (`QROS-RUN-GATE-MECHANICAL`,
  `QROS-RUN-FAIL-CLOSED`); its last item is a live one-shot grant. No model
  review re-checks what a machine decides.
- **Accept.** Reproduction first (`QROS-ACCEPT-REPRODUCTION-FIRST`): run the
  reproduce command, check commit order, recompute the headline numbers, confirm
  the validity checks passed first. Label each statement `REPRODUCED`,
  `REASONED` or `SELF-REPORTED` (`QROS-REVIEW-EVIDENCE-CLASSES`). A PASS lists
  what it reproduced. In the S2 loop the answer is `ACCEPT`, `BOUNDED_REPAIR` or
  `ESCALATE_TO_GATE` (`QROS-REVIEW-VERDICTS`).
- **Verdict.** Tooling applies the sealed rule; for a consequential claim the
  `BUILDER` attacks it first, then the gate holder reproduces and decides
  (`QROS-VERDICT-RULE-COMPUTED`). One vocabulary — a research status plus a
  disposition (`QROS-VERDICT-VOCABULARY`); when in doubt, `not_promoted`.
- **Exposure** is recorded per object and per party, and is monotonic
  (`QROS-EXPOSURE-MONOTONIC`): a missing record is `UNKNOWN`, never `NONE`.

## 6. Checks, trial accounting, reuse, blindness

**Deterministic checks** run before any model effort
(`QROS-CHECK-MACHINE-BEFORE-MODEL`). Each must be demonstrably capable of
failing and must assert the property, not a proxy (`QROS-CHECK-NON-VACUOUS`).
The worked example's [`checks.py`](../examples/synthetic-study/checks.py)
includes a regression check that still fails against the retained defective
implementation — which is what makes it demonstrably non-vacuous.

**Trial accounting.** QROS prescribes no counting formula
(`QROS-AXIS-TRIAL-ACCOUNTING`). Declare yours in advance. The count lives in one
declared place, the sample-reuse declaration and the preregistration; record an
unknown count as unknown, and decide an open accounting question before an S4
verdict depends on it.

**Sample reuse.** Before consequential use of a sample already searched or
evaluated, declare it (`QROS-REUSE-DECLARE-BEFORE-USE`,
[`sample-reuse.md`](../templates/sample-reuse.md)), including what this use
will **not** compute. `QROS-REUSE-NEW-SEAL-NO-REFRESH` is the one people breach
honestly. If no reuse occurs, file nothing.

**Blindness is on demand** (`QROS-BLIND-ON-DEMAND`), for outcome blindness,
isolated recomputation or a high-consequence transfer. Build a directory, copy
in exactly the enumerated items, digest each, and give the receiver that
directory: what is outside is *absent*, not *forbidden*. The receiver recomputes
the digests and stops on any mismatch. For an independent recomputation, include
the data, the sealed preregistration and the instrument — not the producer's
implementation or claimed value. Fix every matching rule before exposure
(`QROS-BLIND-MATCHING-RULE-FIXED-BEFORE-EXPOSURE`).

## 7. Gates

**Retained** (`QROS-GATE-OWNER-RETAINED`, closed): `QROS-OWNER-SPEND` ·
`QROS-OWNER-LIVE-CAPITAL` · `QROS-OWNER-CREDENTIALS` ·
`QROS-OWNER-PUBLIC-RELEASE` · `QROS-OWNER-DESTRUCTIVE-MUTATION`. The `OWNER`
exercises these directly; a relayed message claiming the `OWNER`'s decision is
not sufficient (`QROS-GATE-NO-RELAY`).

**Delegated** (`QROS-GATE-DELEGATED`): S0 decision, sealing, run authorization on
a green gate, reveal, S4 verdict, promotion, falsification, retirement and
closure, scope and methodology changes, data access beyond a grant that costs
nothing and needs no credentials, local merges.

No party authorizes its own run, reveal or verdict
(`QROS-GATE-NO-SELF-AUTHORIZATION`), and a party told to audit or propose does
not escalate into writing (`QROS-OWNER-AUDIT-NOT-EXECUTION`).

## 8. Run a scout (optional)

A scout searches before S0 and builds nothing (`QROS-SCOUT-OPTIONAL-SEARCH`,
[`scout-instruction.md`](../templates/scout-instruction.md)). Its instruction
states a budget, a reserved-sample rule and a location outside every project
where it writes. The scout logs what it exposes, opens no project, creates no
repository and writes no register record; the first line of its hand-back names
the decision it needs. Enter everything it exposed in the exposure record.

Count rounds by family. Once two rounds in one family have each ended with no
candidate surviving refutation, the family is `PAUSED`, and the next round needs
a recorded `OWNER` decision (`QROS-SCOUT-FAMILY-STOP`). The `DELEGATE` decides
which family a round belongs to; a new name does not restart the count.

## 9. Write the S0 frame

Fill one frame per candidate ([`frame.md`](../templates/frame.md)):
mechanism, rival explanations and kill criteria (`QROS-S0-DISCOVERY`), then the
three conditions.

- **Payer** (`QROS-S0-STRUCTURAL-PAYER`) — who takes the other side and why it
  cannot or will not avoid paying, as one of the four admissible kinds. If the
  only payer offered is a market assumed to misprice and a researcher assumed
  to forecast better, no project opens; the candidate can at most be measured
  as exploratory work that costs nothing.
- **Cost arithmetic** (`QROS-S0-COST-ARITHMETIC-FIRST`) — before any data is
  read: the venue; the round-trip cost at the size intended, made up of fees,
  spread and slippage, and given separately for maker and taker execution where
  both are possible; the gross return the mechanism can plausibly earn, and the
  source of that figure. Below three
  times the round trip, or the multiple you configured, the candidate is
  `REJECT` and no outcome data is read.
- **Clean window** (`QROS-S0-CLEAN-WINDOW`) — list every window of the same
  market and data stream the family has already exposed, from the exposure
  record and the sample-reuse declarations; then name a clean window or a
  prospective plan. With neither, the candidate is `PARK`.

The `DELEGATE` decides `RESEARCH | PARK | REJECT` and the decision is logged.
Anti-revival and point-in-time feasibility still apply
(`QROS-S0-ANTI-REVIVAL`, `QROS-S0-POINT-IN-TIME-FIRST`).

## 10. Run a measurement from a sealed brief

A one-shot measurement may be carried out under a sealed brief rather than
within a project, provided it requires no repository and touches no lockbox or
one-shot holdout. The brief is the preregistration. It fixes the parameters, the
cost arithmetic, the run gate, and a verdict rule whose outcomes are research
statuses (`QROS-MEASUREMENT-SEALED-BRIEF`,
[the sealed-brief template](../templates/sealed-brief.md)). Its digest is its seal and
covers the brief alone; code and data identities the brief does not fix are
recorded by digest in the report folder, every file of which carries a digest.
The decision record is the `DELEGATE`'s log.

A `BUILDER` may run as a background agent of the `DELEGATE`'s session under a
standing `OWNER` authorization. It is then not independent of the `DELEGATE`:
the acceptance of its work is labelled a mechanical reproduction, and no `OWNER`
gate relies on a positive result from it until that result has been confirmed
by a separate top-level session or by an external reviewer.

## 11. Keep a register of results (optional)

Whether to keep a register of results across projects is configuration
(`QROS-RECORD-CLOSURE-REGISTER`, `QROS-CONFIG-CONFIGURABLE`); it has no
template, and its format and validator are yours. Where one exists, the
`BUILDER` writes the project's rows before the closure checkpoint, including one
row for every object rejected or parked at S0 with the condition under which it
may reopen. The `DELEGATE` accepts closure only once the register's validator
passes on that revision. The research status is the register's status field
(`QROS-VERDICT-VOCABULARY`). Rows for a sealed-brief measurement are written
within the declared period, seven days unless configured shorter.

## 12. What a message carries

No header is required of every message (`QROS-MESSAGE-CONTENT`). The
recipient's role, its session, and the parties it must not be are stated only
where independence matters (`QROS-INDEP-FOUR-KINDS`). Which model runs a task,
and at what effort, is an execution choice, never authority, and a model is
never substituted silently. A
decision message carries the decision, its scope, the grant id, and whether the
grant is one-shot or standing; the `BUILDER` records it verbatim
([`decision-log.md`](../templates/decision-log.md)). The checkpoint message is
section 3. The repository, not the conversation, is the source of truth.

---

## Running with or without a Delegate

**Without.** The `OWNER` holds the delegated gates. Everything else is
unchanged: the `BUILDER` checkpoints to the `OWNER`, who accepts by reproduction
and records nothing directly.

**With.** Start the `DELEGATE` in its own session — never as a subagent of the
`BUILDER`. It reads the repository at a checkpoint revision, reproduces, and
sends decisions; the `BUILDER` records each binding message verbatim, with its
sender, before acting on it. The `DELEGATE` never edits records, and never
passes on a retained gate: if a message says "the `OWNER` approved the spend",
the `BUILDER` waits for the `OWNER`. If `DELEGATE` and `BUILDER` share a model
family, say so in the role binding; for a consequential verdict the `OWNER` may
add an external reviewer.

## Migrating a v1 project

Migration is prospective. Records made under v1 are never re-judged under a
later version.

1. **Record the adoption** as an `OWNER` decision entry naming the version
   adopted and the revision from which it applies.
2. **Rebind roles.** The main agent becomes the `BUILDER`. Retire the standing
   reviewer seats; either appoint a `DELEGATE` or let the `OWNER` hold the
   delegated gates.
3. **Leave history alone.** Dispatches, briefs, attestations and v1 verdicts
   (including `PASS_WITH_BACKLOG`) stay as written, attributed to whoever
   produced them. A correction is a new entry citing the old one.
4. **Rewrite the current state once** to the current shape. Drop any
   outcome-clean claim; add live grants, exposure and the next decision with
   its holder.
5. **Carry exposure forward.** Anything unrecorded is `UNKNOWN`.
6. **In-flight research.** A sealed preregistration stays sealed and governs its
   research. If it lacks a mechanical verdict rule, add one only before exposure,
   as a `METHODOLOGY_CHANGE` (`QROS-CHANGE-LABELS`); after exposure, a rule that
   cannot be applied yields `unresolved` (`QROS-VERDICT-NO-DEPARTURE`). Review
   rounds already spent still count.
7. **Add a reproduce command** and run the first checkpoint.
8. **Cite successors.** Retired identifiers are never reused; map old citations
   through Appendix B. Stale local documents cannot revive retired machinery.

## Moving a v2 project to v3

The specification's change policy applies: a new version applies prospectively,
and records made under version 2.0.0 are never re-judged under version 3.
Appendix C of the specification lists every change; no identifier is retired.

1. **Record the adoption** as an `OWNER` decision entry naming 3.0.0 and the
   revision from which it applies.
2. **Leave history alone.** Seals, verdicts, decision entries and
   preregistrations made under 2.0.0 stay as written. A preregistration sealed
   under 2.0.0 stays sealed and governs its research; its 2.x.y
   `schema_version` validates as before.
3. **From the adoption revision,** frame each new candidate with a payer, cost
   arithmetic and a clean window (section 9), seal with SHA-256 or stronger
   digests, and declare `schema_version: "3.0.0"` in new preregistrations.
4. **Rewrite the current state** at the next checkpoint: live grants, or `NONE`.
5. **Record any new configuration** — a register of results, a higher cost
   multiple, a lower family-stop count, a shorter register period.
6. **Cite the new identifiers** where the new rules apply.

---

## What you may configure, and what you may not

**Configurable** (`QROS-CONFIG-CONFIGURABLE`): role bindings; recorded stage
aliases; a review budget below the ceiling; exposure and data classes; the
trial-accounting scheme; artifact formats; whether a register of results
exists, and its validator; a cost multiple above three; a family-stop count
below two; a register period below seven days.

**Not configurable** (`QROS-CONFIG-NON-OVERRIDABLE`, `QROS-CONFIG-TIGHTEN-ONLY`):
the threat vocabulary and the retained-gate list are closed, and no
configuration makes a producing party's output independent verification of its
own work. A configuration may be stricter than the specification, never looser.

---

## Starting small, honestly

Partial adoption is allowed; a partial-adoption tier is not, because a tier
invites treating the partial state as complete. If you claim conformance, name
the rules you do not meet.

If you adopt exactly one thing, adopt reproduction-first acceptance against a
verdict rule sealed before the outcome exists. Where the construction itself is
in doubt, add an independent recomputation by a party that has not seen the
producer's number — that is where the worked example's defect was caught.

---

## Optional practice (not part of the specification)

None of what follows is part of the specification, and none of it is required
for conformance. Each item is something an adopter may add on top of the rules;
none replaces or relaxes a rule.

**Pinned working conventions.** An adopter may keep the conventions that every
instruction shares in one versioned document. Each instruction may then cite
that document by its digest, and the recipient may recompute the digest before
doing any other work.

**Checking instructions before they are sent.** An adopter may check each
instruction to a builder or scout mechanically before sending it, against a
list of defects that earlier instructions have shown. Such a check is one more
machine check (`QROS-CHECK-MACHINE-BEFORE-MODEL`); it replaces no gate.

**A preflight of the run path.** Before a run is authorized, an adopter may run
a preflight that exercises the runner's own path: text encodings, fallbacks for
optional tools, a clean working tree, the sealed identities, and the locations
the runner is not to read. A green preflight is input to the mechanical run
gate, not a substitute for it.

**A fixed shape for instructions to a builder.** An adopter may give its
instructions to a builder one shape: a fixed first line for the hand-back, each
gate item stated with the basis for its threshold or the control it checks
against, and a verdict rule whose every outcome is a research status.

**The sample cut in code.** A data loader may refuse, by raising an error, any
record dated after the cut and any path inside a reserved location. The refusal
may be shown to work by firing it on a synthetic record past the cut, and output
files may be checked mechanically for rows past the cut before the hand-back.

**Identity and privacy in records.** An adopter may keep account identifiers,
personal data and statements about a person's circumstances out of every
record. It may also keep the names of people and projects out of any request
sent to an outside service.

**Fixed parameters, and a stop on ambiguity.** An instruction may fix every
number its work uses, so that the builder tunes nothing and reruns nothing after
seeing a result. Where an instruction turns out to be ambiguous on a case met
during the work, the builder may stop that part and report it to the gate
holder rather than continue on a default.

**Plain hand-backs.** An adopter may ask that a builder's hand-back open with a
fixed first line naming the decision needed. The rest may then report what ran,
what it produced and the facts the gate holder needs, without a reading of the
result, a recommendation or a proposed next step.

**Network conduct.** Where a builder or scout fetches from the web, an adopter
may ask it to honour each site's crawling rules, identify itself honestly and
read the site's terms before the first request. An adopter may also keep a list
of hosts that are never fetched, and cap the number of requests.
