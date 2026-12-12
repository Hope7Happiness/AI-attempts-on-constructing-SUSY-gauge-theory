"""Exact periodic label sums. Run with python3 -I -B check_replica_selector.py."""

from fractions import Fraction
from itertools import product


def enumerate_ring(labels, period, retention):
    # Keep the common denominator (M*b)^period out of every path weight.
    a, b = retention.as_integer_ratio()
    stay = b + (labels - 1) * a
    refresh = b - a
    total = 0
    matching = [0] * (period + 1)
    for path in product(range(labels), repeat=period):
        same = sum(path[i - 1] == path[i] for i in range(period))
        weight = stay**same * refresh**(period - same)
        total += weight
        for p in range(period + 1):
            if path[0] == path[p % period]:
                matching[p] += weight
    scale = (labels * b)**period
    return Fraction(total, scale), [Fraction(value, total) for value in matching]


def verify():
    trace_cases = ratio_cases = bound_cases = 0
    for labels in range(1, 5):
        for period in range(2, 7):
            for s in map(Fraction, (0, "1/3", "3/4", 1)):
                trace, matching = enumerate_ring(labels, period, s)
                predicted_trace = 1 + (labels-1) * s**period
                assert trace == predicted_trace
                trace_cases += 1
                for p, actual in enumerate(matching):
                    r = period - p
                    expected = ((1 + (labels-1) * s**p) *
                                (1 + (labels-1) * s**r) /
                                (labels * predicted_trace))
                    assert actual == expected
                    ratio_cases += 1
                    for q in {s, (1+s)/2}:
                        for gap in range(min(p, r)+1):
                            upper = Fraction(1, labels) + 2*q**gap + labels*q**period
                            assert actual <= upper
                            bound_cases += 1
    print(f"trace_cases={trace_cases} matching_ratios={ratio_cases} clipping_bounds={bound_cases}")


if __name__ == "__main__":
    verify()
