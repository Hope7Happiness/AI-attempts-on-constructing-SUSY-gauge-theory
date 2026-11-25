#!/usr/bin/env python3
"""Exact finite checks supporting, but not proving, the boundary estimates.

Checks all free-edge/plaquette incidences on representative periodic
geometries, the Haar radial normalization, the Young/tilt arithmetic,
and the failure of the proposed spatial weighting to preserve a mixed
plaquette-face tangency condition. Analytic reconstruction constants,
the Poincare theorem, and any continuum limit are not certified here.
"""

from collections import Counter
from itertools import combinations, product
import json

import sympy as s


def incidence(periods):
    cells = tuple(product(*(range(n) for n in periods)))
    forced = set()
    for x in cells:
        relative = tuple(v % 3 for v in x)
        if any(relative):
            axis = max(i for i in range(4) if relative[i])
            parent = list(x)
            parent[axis] -= 1
            forced.add((tuple(parent), axis))
        for axis in range(4):
            if relative[axis] == 2 and all(
                relative[j] == 0 for j in range(4) if j != axis
            ):
                forced.add((x, axis))

    free = {(x, a) for x in cells for a in range(4)} - forced

    def move(x, axis):
        y = list(x)
        y[axis] = (y[axis] + 1) % periods[axis]
        return tuple(y)

    counts = Counter()
    neighbors = {edge: set() for edge in free}
    plaquette_sizes = Counter()
    for x in cells:
        for a, b in combinations(range(4), 2):
            edges = {
                (x, a), (move(x, a), b), (move(x, b), a), (x, b)
            }
            active = edges & free
            assert active, (x, a, b)
            plaquette_sizes[len(active)] += 1
            counts.update(active)
            for edge in active:
                neighbors[edge].update(active - {edge})

    volume = len(cells) // 81
    assert len(free) == 240 * volume
    assert max(counts.values()) == 6
    assert max(map(len, neighbors.values())) <= 18
    return {
        "periods": periods,
        "coarse_sites": volume,
        "free_edges": len(free),
        "plaquettes": sum(plaquette_sizes.values()),
        "maximum_incidence": max(counts.values()),
        "maximum_adjacency_degree": max(map(len, neighbors.values())),
        "plaquette_free_edge_histogram": dict(sorted(plaquette_sizes.items())),
    }


radius = s.symbols("radius", positive=True)
haar_log = -2 * s.log(s.sin(radius / 2) / (radius / 2))
haar_radial = s.diff(haar_log, radius, 2)
haar_tangential = s.diff(haar_log, radius) / radius
assert s.trigsimp(
    haar_radial - (s.csc(radius / 2) ** 2 / 2 - 2 / radius**2)
) == 0
assert s.trigsimp(
    haar_tangential - (2 / radius - s.cot(radius / 2)) / radius
) == 0
assert s.limit(haar_radial, radius, 0) == s.Rational(1, 6)
assert s.limit(haar_tangential, radius, 0) == s.Rational(1, 6)

boundary_constant = s.symbols("boundary_constant", positive=True)
young_parameter = 1 / (12 * boundary_constant)
assert s.cancel(6 * boundary_constant * young_parameter) == s.Rational(1, 2)
assert s.Rational(1, 2) - s.Rational(1, 8) - s.Rational(1, 8) == s.Rational(1, 4)
assert s.Rational(1, 4) - s.Rational(1, 8) == s.Rational(1, 8)

coupling, hessian, threshold, count = s.symbols(
    "coupling hessian threshold count", positive=True
)
tilt = hessian * threshold / (8 * s.sqrt(3) * coupling**2)
exponent = -count * threshold * tilt / s.sqrt(3)
exponent += 4 * coupling**2 * count * tilt**2 / hessian
assert s.simplify(exponent + hessian * count * threshold**2 / (48 * coupling**2)) == 0

# One admissibility normal involves at least two adjacent free directions.
# A vector tangent to that face need not remain tangent after unequal
# spatial weights. This is an exact obstruction to the naive conjugation.
normal = s.Matrix([1, 1]) / s.sqrt(2)
tangent = s.Matrix([1, -1]) / s.sqrt(2)
weight = s.diag(1, 2)
assert (normal.T * tangent)[0] == 0
weighted_normal_component = (normal.T * weight * tangent)[0]
assert weighted_normal_component == -s.Rational(1, 2)

result = {
    "status": "passed",
    "scope": (
        "Exact finite combinatorics, radial Haar derivatives, coefficient "
        "arithmetic and a boundary-domain obstruction. No analytic theorem "
        "or milestone completion is certified by these checks."
    ),
    "incidence_checks": [
        incidence((3, 3, 3, 3)),
        incidence((6, 3, 3, 3)),
        incidence((6, 6, 3, 3)),
        incidence((9, 3, 3, 3)),
    ],
    "haar_hessian_limits": ["1/6", "1/6"],
    "boundary_gradient_cost": "1/2",
    "poincare_gap_coefficient": "1/4",
    "tilted_gap_coefficient": "1/8",
    "bad_link_exponent": "-c_0 * m * r**2 / (48 * g**2)",
    "weighted_tangency_counterexample": str(weighted_normal_component),
}
print(json.dumps(result, indent=2))
