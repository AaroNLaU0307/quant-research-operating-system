"""The one reproduce command of PROJECT_SYNTHETIC_002 (QROS-RECORD-REPRODUCE-COMMAND).

Standard library only. Usage, from this folder:  reproduce.py
It regenerates the data, checks the verdict code against the sealed rule, recomputes
the seal digests, checks the decision log's order, reruns the development run, the
gate, the run, the independent recomputation and the verdict, and checks the register
rows, the pinned numbers and the relative links. One PASS or FAIL line per step; it
exits non-zero on any difference and writes only data/ and out/.
"""

import json
import math
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import runner  # noqa: E402
import verdict  # noqa: E402

RECORDS = ("03-preregistration.yaml", "07-acceptance.md", "08-research-state.md", "STUDY.md")
CHAIN = ("seal", "grant", "consumption", "reveal", "verdict")
NEEDS = {"S1_DESIGN_SEAL": 1, "S2_BUILD": 1, "S3_RUN": 3, "S4_VERDICT": 5, "STOP": 5}
STATUSES = ("confirmed", "supported", "not_promoted", "falsified", "active",
            "archived", "experimental", "unresolved")
DISPOSITIONS = "RUN_TO_VERDICT CLOSED_PRE_OUTCOME PARKED_PRE_OUTCOME NOT_STANDALONE".split()
ROW = "- order: %d\n      condition: \"%s\"\n      research_status: %s\n"
REGISTER = r"^\| `([A-Z_]+)` \| `([a-z_]+)` \| `([A-Z_]+)` \| `(E-\d+)` \| (.*) \|$"
PINNED = r"\b([A-Z][A-Z0-9_]+) = (-?\d+(?:\.\d+)?)\b"
FAILED, VALUES = [], {}


def step(name, ok, detail):
    print("%s %s — %s" % ("PASS" if ok else "FAIL", name, detail))
    FAILED.extend([] if ok else [name])


def child(*args):
    proc = subprocess.run([sys.executable, "-B", "-X", "utf8"] + list(args), cwd=HERE,
                          capture_output=True, text=True, encoding="utf-8")
    for line in (proc.stdout + proc.stderr).splitlines():
        print("    " + line)
        VALUES.update(re.findall(r"^([A-Z][A-Z0-9_]+) = (-?[0-9.]+)$", line))
    return proc.returncode


def section(text, key):
    m = re.search(r"^%s:[ \t]*$(.*?)(?=^[^ \t\n])" % key, text, re.S | re.M)
    return m.group(1) if m else ""


def main():
    step("1 data regenerated", child("generate.py", "--out", "data") == 0, "seed 4242")
    pre = runner.text(runner.PREREG)
    rules = section(pre, "verdict_rule")
    missing = [c for (o, _, _, st, _), c in zip(verdict.RULES, verdict.conditions())
               if ROW % (o, c, st) not in rules]
    thr = "  value: %r\n" % verdict.THRESHOLD in section(pre, "decision_threshold")
    extra = "; missing %s" % missing if missing else ""
    step("2 verdict code restates the sealed rule", not missing and thr,
         "%d conditions and threshold %r found by exact text%s"
         % (len(verdict.RULES), verdict.THRESHOLD, extra))

    man, m_dig = json.loads(runner.text(runner.MANIFEST)), runner.digest(runner.MANIFEST)
    bad = []
    for f in man["entries"]:
        got = runner.digest(f["path"], f["covers"] == "preregistration")
        print("    sha256 %s %s" % (got, f["path"]))
        bad += [f["path"]] if got != f["sha256"] else []
    print("    sha256 %s %s, the manifest" % (m_dig, runner.MANIFEST))
    entries = runner.log_entries()
    carried = [runner.value(pre.split("\nseal:")[1], "manifest_digest")]
    key = {"seal": "manifest_digest", "grant": "seal"}
    carried += [runner.value(e["text"], key[e["type"]]) for e in entries
                if e["type"] in key]
    step("3 seal manifest", not bad and len(carried) >= 2 and set(carried) == {m_dig},
         "%d digests recomputed; manifest digest carried %d times%s"
         % (len(man["entries"]), len(carried), "; differ %s" % bad if bad else ""))

    state = runner.text("08-research-state.md")
    stage = (re.findall(r"^\| Stage \| `([A-Z0-9_]+)`", state, re.M) or ["UNKNOWN"])[0]
    first = [min([e["n"] for e in entries if e["type"] == t] or [0]) for t in CHAIN]
    have = [n for n in first if n]
    utcs = [runner.value(e["text"], "utc") for e in entries]
    ok = ([e["n"] for e in entries] == list(range(1, len(entries) + 1))
          and utcs == sorted(utcs) and first[:len(have)] == have == sorted(have)
          and len(have) >= NEEDS.get(stage, 9))
    step("4 decision log order", ok, "%d entries; first %s at %s; state page stage %s"
         % (len(entries), ", ".join(CHAIN[:len(have)]), have, stage))

    step("5 development run", child("runner.py", "dev") == 0, "no grant: no sealed outcome")
    if first[1]:
        before, at = "E-%d" % (first[1] - 1), "E-%d" % first[1]
        step("6 run gate before the grant", runner.gate(before, False), "as of %s" % before)
        step("7 run gate at the grant", runner.gate(at, True), "as of %s" % at)
    if first[2]:
        step("8 run on the confirmation window", child("runner.py", "run") == 0,
             "the grant is consumed: this run replays it")
        rc = child("recompute.py")
        mine, theirs = VALUES.get("SYNTH_NET_MEAN_B"), VALUES.get("RECOMPUTED_NET_MEAN_B")
        alone = not re.search(r"^\s*(import|from)\s+(runner|verdict)\b",
                              runner.text("recompute.py"), re.M)
        same = rc == 0 and alone and mine is not None and theirs == mine
        if same:
            VALUES["DIFFERENCE_B"] = "%.6f" % abs(float(theirs) - float(mine))
            print("    DIFFERENCE_B = %s" % VALUES["DIFFERENCE_B"])
        step("9 independent recomputation", same, "recompute.py does not import runner.py")
        status, disp, row, why = verdict.apply_verdict_rule(
            float(mine) if mine is not None else None, mine is not None)
        v = [e["text"] for e in entries if e["type"] == "verdict"][:1]
        logged = tuple(runner.value(v[0], k) for k in ("research_status", "rule_applied")) \
            if v else None
        step("10 verdict from the sealed rule", logged in (None, (status, str(row))),
             "%s, %s, %s; the log records %s"
             % (status, disp, why, logged or "no verdict yet"))

    VALUES["MDE_U"] = "%.6f" % ((1.644854 + 0.841621) * 25.0 / math.sqrt(2000))
    VALUES["T_AT_SESOI"] = "%.6f" % ((6.0 / 25.0) * math.sqrt(250) * math.sqrt(8))
    print("    MDE_U = %s\n    T_AT_SESOI = %s" % (VALUES["MDE_U"], VALUES["T_AT_SESOI"]))
    if first[4]:
        rows = re.findall(REGISTER, runner.text("09-register.md"), re.M)
        by_id = {e["id"]: e["text"] for e in entries}
        bad = [r[0] for r in rows if r[1] not in STATUSES or r[2] not in DISPOSITIONS
               or r[3] not in by_id or runner.value(by_id[r[3]], "research_status") != r[1]
               or runner.value(by_id[r[3]], "disposition") != r[2]
               or (r[2].endswith("PRE_OUTCOME") and not r[4].strip("` "))]
        step("11 register rows", len(rows) >= 2 and not bad, "%d rows%s"
             % (len(rows), "; bad %s" % bad if bad else ""))

    found, wrong = set(), []
    for name in RECORDS:
        for key, val in re.findall(PINNED, runner.text(name)):
            found.add(key)
            wrong += ["%s %s = %s" % (name, key, val)] if VALUES.get(key) != val else []
    step("12 pinned numbers in the records", bool(found) and not wrong, "%d names: %s%s" % (
        len(found), ", ".join(sorted(found)), "; differ %s" % wrong if wrong else ""))
    links = [ln for n in sorted(os.listdir(HERE)) if n.endswith(".md")
             for ln in re.findall(r"\]\(([^)#\s]+)", runner.text(n)) if "//" not in ln]
    broken = [ln for ln in links if not os.path.exists(runner.path(ln))]
    step("13 relative links", links and not broken, "%d links in this folder's markdown%s"
         % (len(links), "; broken %s" % broken if broken else ""))
    print("SUMMARY %s" % ("FAILED " + ", ".join(FAILED) if FAILED else "every step agrees"))
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
