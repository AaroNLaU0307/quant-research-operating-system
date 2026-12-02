# Scout Instruction — `<SCOUT_ID>`

> This template operationalizes `QROS-SCOUT-OPTIONAL-SEARCH` ·
> `QROS-SCOUT-FAMILY-STOP` · `QROS-EXPOSURE-MONOTONIC`.
>
> `../SPEC.md` (3.0.0) is the sole normative source. This is a form to fill; it
> defines no rule.

A scout is an optional exploratory search before S0. It builds nothing, opens no
project, creates no repository and writes no register record.

---

| | |
|---|---|
| Family | `<FAMILY_ID>` · rounds in this family so far that ended with no candidate surviving refutation: `<n>` |
| Question | `<what the scout looks for, in a line or two>` |
| Budget | `<the bound on the search: time, effort or count>` |
| Reserved-sample rule | `<what the scout must not read or compute on; which samples stay unexposed>` |
| Writes to | `<a declared location outside every project>` |
| Logs | what it exposes: `<where the log is kept>` |
| Hand-back, first line | names the decision the scout needs: `<the decision>` |

The scout stays within its budget and its reserved-sample rule. Everything it
exposed is entered in the exposure record (`QROS-EXPOSURE-MONOTONIC`).

Once two search rounds in one family have each ended with no candidate surviving
refutation, the family is `PAUSED`, and another round starts only on a recorded
`OWNER` decision (`QROS-SCOUT-FAMILY-STOP`). Whether a round belongs to the family
is decided by the `DELEGATE`.
