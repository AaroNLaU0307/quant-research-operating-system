"""The runner of PROJECT_SYNTHETIC_002: run gate, data rules, validity check, primary.

Standard library only. Usage, from this folder:
    runner.py gate --as-of E-4   the run gate on the decision log as of that entry
    runner.py dev                the development window; no sealed outcome
    runner.py run                the confirmation window, behind the gate and the
                                 one-shot grant; writes the consumption entry first
Every digest is SHA-256 of a file's bytes with each CRLF read as LF.
"""

import hashlib
import json
import math
import os
import re
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
PREREG, MANIFEST = "03-preregistration.yaml", "04-seal-manifest.json"
LOG = "05-decision-log.md"
WINDOWS = {"development": (1, 2000), "confirmation": (2001, 4000)}
LAST_SESSION, FLOW_MIN, COST_U = 4000, 900, 6.0
HEADER = "session,entry_min,flow_min,exit_min,gross_u"


def path(name):
    return os.path.join(HERE, *name.split("/"))


def digest(name, before_seal=False):
    data = open(path(name), "rb").read().replace(b"\r\n", b"\n")
    if before_seal:
        data = data[:data.index(b"\nseal:") + 1]
    return hashlib.sha256(data).hexdigest()


def text(name):
    with open(path(name), encoding="utf-8") as fh:
        return fh.read()


def value(block, key):
    pattern = r"^[ \t]*%s:[ \t]*\"?([^\"\n#]+?)\"?[ \t]*(#.*)?$" % re.escape(key)
    m = re.search(pattern, block, re.M)
    return m.group(1).strip() if m else None


def log_entries():
    blocks = re.findall(r"^```yaml\n(.*?)^```", text(LOG), re.S | re.M)
    return [{"id": value(b, "id"), "n": int(value(b, "id")[2:]), "type": value(b, "type"),
             "text": b} for b in blocks]


def load(window, grant_ok=False):
    """Data rules, checked in code: window, terminal period, missing sessions."""
    if window == "confirmation" and not grant_ok:
        raise PermissionError("the confirmation window needs a green gate and a grant")
    lo, hi = WINDOWS[window]
    lines = text("data/%s.csv" % window).split("\n")
    if lines[0] != HEADER:
        raise ValueError("unexpected header in %s" % window)
    rows = []
    for line in filter(None, lines[1:]):
        s, entry, flow, exit_, gross = line.split(",")
        if int(s) > LAST_SESSION:
            raise ValueError("terminal period: session %s is after %d" % (s, LAST_SESSION))
        if not lo <= int(s) <= hi:
            raise ValueError("window: session %s is outside the %s window" % (s, window))
        rows.append((int(s), int(entry), int(flow), int(exit_), float(gross)))
    if [r[0] for r in rows] != list(range(lo, hi + 1)):
        raise ValueError("missing data: the %s sessions are not complete" % window)
    return rows


def validity(rows):
    """The sealed validity check: every trade is open when the flow arrives."""
    for s, entry, flow, exit_, _ in rows:
        if not entry < flow == FLOW_MIN < exit_:
            return False, "session %d: the trade is not open when the flow arrives" % s
    return True, "all %d trades are open when the flow arrives" % len(rows)


def measure(window, grant_ok=False):
    rows = load(window, grant_ok)
    ok, why = validity(rows)
    if not ok:
        return ok, why, None
    net = [g - COST_U for _, _, _, _, g in rows]
    n = len(net)
    mean = math.fsum(net) / n
    sd = math.sqrt(math.fsum([(x - mean) * (x - mean) for x in net]) / (n - 1))
    return ok, why, (mean, n, sd, mean / (sd / math.sqrt(n)))


def refuses():
    try:
        load("confirmation")
    except PermissionError:
        return True
    return False


def gate(as_of, need_grant):
    """Print the eight gate items; return True when the gate is green."""
    entries = [e for e in log_entries() if e["n"] <= int(as_of[2:])]
    files, m_dig = json.loads(text(MANIFEST))["entries"], digest(MANIFEST)
    seals = [e for e in entries if e["type"] == "seal"]
    pre = [f for f in files if f["covers"] == "preregistration"][0]
    sealed = value(text(PREREG).split("\nseal:")[1], "manifest_digest")
    items = [("preregistration binding", digest(pre["path"], True) == pre["sha256"]
              and sealed == m_dig and bool(seals)
              and value(seals[-1]["text"], "manifest_digest") == m_dig, "seal %s" % m_dig)]
    for kind in ("code", "data"):
        same = all(os.path.exists(path(f["path"])) and digest(f["path"]) == f["sha256"]
                   for f in files if f["covers"] == kind)
        items.append(("%s identity" % kind, same, "every %s entry of the manifest" % kind))
    items += [("environment identity", True, "not relevant: standard library only"),
              ("runner safety", refuses(), "the confirmation loader refuses, no grant"),
              ("replay", measure("development") == measure("development"),
               "the development run, twice, gives identical results")]
    seen = [e for e in entries if e["type"] in ("consumption", "reveal", "verdict")]
    items.append(("outcome-access state", not seen, "no consumption, reveal or verdict"))
    grants = [e for e in entries if e["type"] == "grant"]
    if not grants:
        items.append(("live one-shot grant", False if need_grant else None,
                      "no grant entry as of %s" % as_of))
    else:
        g = grants[-1]
        live = value(g["text"], "mode") == "ONE_SHOT" and value(g["text"], "seal") == m_dig
        items.append(("live one-shot grant", live, "%s, ONE_SHOT, covers seal %s..."
                      % (g["id"], m_dig[:12])))
    print("run gate on the decision log as of %s" % as_of)
    for i, (name, ok, why) in enumerate(items, 1):
        state = "AWAITING" if ok is None else ("PASS" if ok else "FAIL")
        print("  item %d %-22s %-8s %s" % (i, name, state, why))
    green = all(ok is not False for _, ok, _ in items)
    print("  GATE %s" % ("GREEN" if green else "RED"))
    return green


CONSUMPTION = """
```yaml
id:       E-%d
utc:      "%s"
decider:
  role:   BUILDER
  party:  ROLE_BINDING_BUILDER
type:     consumption
decision: One-shot grant %s consumed by RUN_SYNTHETIC_002 before any outcome is read.
evidence: runner.py run
consumption:
  grant_entry: %s
  run_ref:     RUN_SYNTHETIC_002
  written_before_outcome_access: true
  run_state:   STARTED
```
"""


def run():
    entries = log_entries()
    grants = [e for e in entries if e["type"] == "grant"]
    if not gate(grants[0]["id"] if grants else entries[-1]["id"], need_grant=True):
        print("run refused: the gate is not green; nothing was read")
        return 2
    g = grants[0]["id"]
    used = [e for e in entries
            if e["type"] == "consumption" and value(e["text"], "grant_entry") == g]
    if used and value(used[0]["text"], "written_before_outcome_access") != "true":
        print("run refused: consumption %s was not written ahead" % used[0]["id"])
        return 2
    if used:
        print("grant %s was consumed at %s; this run replays it" % (g, used[0]["id"]))
    else:
        n = entries[-1]["n"] + 1
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(path(LOG), "a", encoding="utf-8", newline="\n") as fh:
            fh.write(CONSUMPTION % (n, now, g, g))
        print("consumption E-%d written before any outcome is read" % n)
    return report("confirmation", measure("confirmation", grant_ok=True))


def report(window, result):
    ok, why, stats = result
    print("validity check: %s; %s" % ("PASS" if ok else "FAIL", why))
    out = {"window": window, "validity": "PASS" if ok else "FAIL"}
    if ok and window == "development":
        out.update({"DEV_NET_MEAN_B": "%.6f" % stats[0], "DEV_N_TRADES": stats[1]})
    elif ok:
        out.update({"SYNTH_NET_MEAN_B": "%.6f" % stats[0], "N_TRADES": stats[1],
                    "SD_NET_B": "%.6f" % stats[2], "T_STAT_B": "%.6f" % stats[3]})
    print("\n".join("%s = %s" % (k, out[k]) for k in sorted(out) if k.isupper())
          if ok else "the primary is not read")
    os.makedirs(path("out"), exist_ok=True)
    with open(path("out/%s.json" % window), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(out, indent=2, sort_keys=True) + "\n")
    return 0 if ok else 3


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:2] == ["gate", "--as-of"] and len(args) == 3:
        sys.exit(0 if gate(args[2], need_grant=False) else 1)
    if args == ["dev"]:
        sys.exit(report("development", measure("development")))
    if args == ["run"]:
        sys.exit(run())
    print(__doc__)
    sys.exit(2)
