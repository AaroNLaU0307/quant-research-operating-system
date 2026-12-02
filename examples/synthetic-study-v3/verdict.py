"""The sealed verdict rule of PREREG_SYNTHETIC_002, as code. Standard library only.

The constants below restate the rule sealed in 03-preregistration.yaml
(`verdict_rule`, `decision_threshold`). They do not parse that file. The seal
manifest covers both files, and reproduce.py checks by exact text that every
condition built here occurs in the preregistration, so the two cannot drift
apart silently.
"""

METRIC = "SYNTH_NET_MEAN_B"
FALSIFY_AT = -6.0
THRESHOLD = 6.0

# (order, operator, bound, research_status, disposition), evaluated in order.
RULES = (
    (1, "<=", FALSIFY_AT, "falsified", "RUN_TO_VERDICT"),
    (2, "<", THRESHOLD, "not_promoted", "RUN_TO_VERDICT"),
    (3, ">=", THRESHOLD, "supported", "RUN_TO_VERDICT"),
)
IF_NOT_APPLICABLE = "unresolved"


def conditions():
    """The condition strings, exactly as the preregistration writes them."""
    return ["%s %s %r" % (METRIC, op, bound) for _, op, bound, _, _ in RULES]


def fires(value, op, bound):
    if op == "<=":
        return value <= bound
    if op == "<":
        return value < bound
    if op == ">=":
        return value >= bound
    raise ValueError("unknown operator %r" % op)


def apply_verdict_rule(value, validity_passed):
    """Return (research_status, disposition, order or NOT_APPLICABLE, reason)."""
    if not validity_passed:
        return IF_NOT_APPLICABLE, "RUN_TO_VERDICT", "NOT_APPLICABLE", \
            "a sealed validity check failed before the primary was read"
    if value is None:
        return IF_NOT_APPLICABLE, "RUN_TO_VERDICT", "NOT_APPLICABLE", \
            "the primary could not be computed"
    for order, op, bound, status, disposition in RULES:
        if fires(value, op, bound):
            return status, disposition, order, "row %d fired" % order
    return IF_NOT_APPLICABLE, "RUN_TO_VERDICT", "NOT_APPLICABLE", "no row fired"
