"""Deterministic synthetic data for PROJECT_SYNTHETIC_002. Standard library only.

Everything here is FABRICATED: the stream, the flow, the venue and the unit.
It describes no market, no instrument and no real research. One unit `u` is a
fabricated unit of return per trade on a fabricated notional.

The process was chosen analytically before any data was generated, so the
outcome of the study was known by design rather than found by looking.

Each synthetic session s = 1 .. 4000 carries one trade that takes the other
side of a fabricated mandated flow arriving at minute FLOW_MIN:

    e_s      = (u_1 + ... + u_12) - 6     u_i uniform on [0, 1), so e_s has
                                         mean 0 and variance 1
    gross_s  = MU + SIGMA * e_s           MU = 9.0 u, SIGMA = 25.0 u
    entry_s  = FLOW_MIN - 1 - int(30 * u_13)        always before the flow
    exit_s   = FLOW_MIN + 1 + int(30 * u_14)        always after the flow

Population values, stated before generation:

    gross per trade              mean 9.0 u, standard deviation 25.0 u
    net of the sealed 6.0 u cost mean 3.0 u, standard deviation 25.0 u
    standard error over 2000     25.0 / sqrt(2000) = 0.559017 u
    sealed threshold 6.0 u       3.0 u above the population net mean, 5.4
                                 standard errors
    falsification bound -6.0 u   9.0 u below it, 16.1 standard errors

So the run is expected to return `not_promoted`. Sessions 1 .. 2000 are the
development window; sessions 2001 .. 4000 are the confirmation window, which
nothing reads before the authorized run.

Randomness comes only from random.Random(SEED).random(); totals use math.fsum.

Usage, from this folder:  generate.py [--out DIR]
Writes <out>/development.csv and <out>/confirmation.csv (not committed).
"""

import argparse
import math
import os
import random

SEED = 4242
MU = 9.0
SIGMA = 25.0
FLOW_MIN = 900
N_DEVELOPMENT = 2000
N_CONFIRMATION = 2000
HEADER = "session,entry_min,flow_min,exit_min,gross_u\n"


def generate(seed=SEED):
    """Return one row per session, in session order, deterministically."""
    rng = random.Random(seed)
    rows = []
    for s in range(1, N_DEVELOPMENT + N_CONFIRMATION + 1):
        e = math.fsum([rng.random() for _ in range(12)]) - 6.0
        gross = MU + SIGMA * e
        entry = FLOW_MIN - 1 - int(30 * rng.random())
        exit_ = FLOW_MIN + 1 + int(30 * rng.random())
        rows.append((s, entry, FLOW_MIN, exit_, gross))
    return rows


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(HEADER)
        for s, entry, flow, exit_, gross in rows:
            fh.write("%d,%d,%d,%d,%.6f\n" % (s, entry, flow, exit_, gross))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    rows = generate()
    write_csv(os.path.join(args.out, "development.csv"), rows[:N_DEVELOPMENT])
    write_csv(os.path.join(args.out, "confirmation.csv"), rows[N_DEVELOPMENT:])
    print("generated sessions 1-%d (development) and %d-%d (confirmation), seed %d"
          % (N_DEVELOPMENT, N_DEVELOPMENT + 1, N_DEVELOPMENT + N_CONFIRMATION, SEED))


if __name__ == "__main__":
    main()
