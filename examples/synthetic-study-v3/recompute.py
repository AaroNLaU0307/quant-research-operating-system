"""Independent recomputation of the primary of PREREG_SYNTHETIC_002.

Written by the DELEGATE for its acceptance and persisted in the project by the
BUILDER when it was received. It does not import the runner, read its output
or use its number. It implements the sealed primary definition directly from
the regenerated confirmation file:

    SYNTH_NET_MEAN_B = mean over the 2000 confirmation trades of (gross_u - 6.0)

Standard library only. Usage, from this folder:  recompute.py
"""

import csv
import math
import os

COST_U = 6.0  # the sealed cost model: taker round trip per trade


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "data", "confirmation.csv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    net = [float(r["gross_u"]) - COST_U for r in rows]
    print("RECOMPUTED_N = %d" % len(net))
    print("RECOMPUTED_NET_MEAN_B = %.6f" % (math.fsum(net) / len(net)))


if __name__ == "__main__":
    main()
