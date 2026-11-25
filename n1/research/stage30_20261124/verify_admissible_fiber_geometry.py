#!/usr/bin/env python3
"""Exact finite checks for the two-link admissible-domain counterexample."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def shifted(site, axis, amount, period):
    out = list(site)
    out[axis] = (out[axis] + amount) % period
    return tuple(out)


def main():
    amplitude = Fraction(1, 16)
    threshold = amplitude - amplitude**3 / 16
    endpoint_lower = amplitude - amplitude**3 / 12
    endpoint_upper = endpoint_lower + amplitude**5 / 480
    midpoint_lower = amplitude - amplitude**3 / 24
    assert endpoint_upper < threshold < midpoint_lower
    assert amplitude**2 / 2 < threshold**2
    assert Fraction(1, 2) < Fraction(255, 256)**2
    assert 1 - 3 * Fraction(1, 4)**2 / 16 == Fraction(253, 256)

    period = 6
    sites = list(product(range(period), repeat=4))
    first = ((1, 1, 1, 0), 0)
    second = ((2, 1, 1, 0), 1)
    chosen = {first: "U1", second: "U2"}
    tree_edges = set()
    for site in sites:
        local = tuple(x % 3 for x in site)
        nonzero = [axis for axis in range(4) if local[axis]]
        if nonzero:
            axis = max(nonzero)
            tree_edges.add((shifted(site, axis, -1, period), axis))
    coarse_path_edges = set()
    for root in product(range(0, period, 3), repeat=4):
        for axis in range(4):
            for step in range(3):
                coarse_path_edges.add((shifted(root, axis, step, period), axis))
    assert all(edge not in tree_edges for edge in chosen)
    assert all(edge not in coarse_path_edges for edge in chosen)
    assert len(tree_edges) == 80 * (period // 3)**4

    counts = {"identity": 0, "single_link": 0, "two_links": 0}
    two_link_words = []
    for site in sites:
        for first_axis in range(4):
            for second_axis in range(first_axis + 1, 4):
                oriented_edges = [
                    ((site, first_axis), 1),
                    ((shifted(site, first_axis, 1, period), second_axis), 1),
                    ((shifted(site, second_axis, 1, period), first_axis), -1),
                    ((site, second_axis), -1),
                ]
                word = [(chosen[edge], sign) for edge, sign in oriented_edges
                        if edge in chosen]
                if not word:
                    counts["identity"] += 1
                elif len(word) == 1:
                    counts["single_link"] += 1
                elif len(word) == 2:
                    counts["two_links"] += 1
                    two_link_words.append(word)
                else:
                    raise AssertionError(word)
    assert counts["single_link"] == 10
    assert counts["two_links"] == 1
    assert two_link_words == [[("U1", 1), ("U2", 1)]]
    assert sum(counts.values()) == 6 * period**4

    result = {
        "status": "passed",
        "arithmetic": "exact rational bounds; no floating-point tolerance",
        "amplitude": str(amplitude),
        "threshold": str(threshold),
        "endpoint_upper_bound": str(endpoint_upper),
        "midpoint_lower_bound": str(midpoint_lower),
        "endpoint_admissibility_margin_lower_bound": str(threshold - endpoint_upper),
        "midpoint_violation_margin_lower_bound": str(midpoint_lower - threshold),
        "fine_period": period,
        "plaquettes_enumerated": sum(counts.values()),
        "plaquette_counts": counts,
        "tree_edges_enumerated": len(tree_edges),
        "chosen_edges_are_free_forest_coordinates": True,
        "chosen_edges_leave_every_coarse_link_identity": True,
        "scope": "Finite certificate for the analytic nonconvexity proof; no correlation bound or milestone completion is certified.",
    }
    output = Path(__file__).with_name("admissible_fiber_geometry_certificate.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
