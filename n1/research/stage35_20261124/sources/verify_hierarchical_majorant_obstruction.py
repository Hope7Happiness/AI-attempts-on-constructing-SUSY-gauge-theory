#!/usr/bin/env python3
"""Exact finite replay of the hierarchical Gram-majorant obstruction.

The proof for arbitrary depth is in hierarchical_majorant_obstruction.md.
This replay checks every relevant nested path at depth two, all phase
orthogonality differences, actual SU(2) adjoint phases, and exact constants.
No physical fermion matrix or source polynomial is truncated or replaced.
"""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

import sympy as s
from sympy.physics.matrices import msigma


def nested_path(target, depth):
    """Expand the actual product of time-first scale-three forest paths."""
    position = [0, 0, 0, 0]
    edges = []
    for level in reversed(range(depth)):
        scale = 3 ** level
        for axis in range(4):
            digit = (target[axis] // scale) % 3
            for _ in range(digit * scale):
                edges.append((tuple(position), axis))
                position[axis] += 1
    assert tuple(position) == target
    return edges


def check_paths():
    depth = 2
    b = 3 ** depth
    child_side = b // 3
    count = 0
    labels_seen = set()
    slices = []
    for n in range(b):
        if n % 3 == 0:
            continue
        slices.append(n)
        marked_time = n - n % 3
        for spatial in product(range(b), repeat=3):
            expected = tuple(x // 3 for x in spatial)
            marked_roots = []
            for start, axis in nested_path((n,) + spatial, depth):
                if axis == 0 and start[0] == marked_time and all(x % 3 == 0 for x in start[1:]):
                    marked_roots.append(tuple(x // 3 for x in start[1:]))
            assert marked_roots == [expected], (n, spatial, marked_roots)
            label = (expected[0] * child_side + expected[1]) * child_side + expected[2]
            labels_seen.add(label)
            count += 1
    assert count == (2 * b // 3) * b ** 3
    assert len(labels_seen) == child_side ** 3
    return {
        "depth": depth,
        "b": b,
        "actual_paths_checked": count,
        "slices_with_temporal_branch": slices,
        "independent_spatial_child_labels": len(labels_seen),
        "fine_sites_per_spatial_child": 27,
        "all_full_source_outputs_retained": 12,
        "original_fine_field_dimension": 12 * b ** 4,
    }


def check_phases():
    # w is a unit-modulus fundamental phase. Its square is the adjoint phase.
    w = s.symbols("w", nonzero=True)
    fundamental = s.diag(1 / w, w)
    adjoint_fundamental = s.diag(w, 1 / w)
    assert fundamental * adjoint_fundamental == s.eye(2)
    assert fundamental.det() == 1
    adjoint = s.Matrix(3, 3, lambda a, b: s.simplify(
        s.trace(msigma(a + 1) * fundamental * msigma(b + 1) * adjoint_fundamental) / 2
    ))
    color_plus = s.Matrix([1, -s.I, 0]) / s.sqrt(2)
    color_minus = s.Matrix([1, s.I, 0]) / s.sqrt(2)
    assert s.simplify(adjoint * color_plus - w ** 2 * color_plus) == s.zeros(3, 1)
    assert s.simplify(adjoint * color_minus - w ** (-2) * color_minus) == s.zeros(3, 1)
    assert (color_plus.H * color_minus)[0] == 0
    assert (color_plus.H * color_plus)[0] == 1
    assert (color_minus.H * color_minus)[0] == 1

    # Orthogonality for M=27, using an exact cyclotomic quotient, not floats.
    M = 27
    z = s.symbols("z")
    cyclotomic = s.Poly(s.cyclotomic_poly(M, z), z)
    checks = 0
    for difference in range(M):
        series = s.Poly(sum(z ** ((difference * i) % M) for i in range(M)), z)
        remainder = series.rem(cyclotomic).as_expr()
        assert remainder == (M if difference == 0 else 0)
        checks += 1
    return {
        "actual_fundamental_SU2_action_checked": True,
        "M": M,
        "cyclotomic_polynomial": str(cyclotomic.as_expr()),
        "all_phase_differences_checked": checks,
        "complex_conjugate_color_phases": 2,
        "full_spinor_dimension": 4,
        "orthonormal_full_field_test_vectors": 2 * 4 * M,
    }


def check_budgets():
    rows = []
    for depth in (2, 3, 4, 5):
        b = 3 ** depth
        a = Fraction(1, b)
        coefficient_squared = a ** 5  # R=1.
        M = (b // 3) ** 3
        quadratic = coefficient_squared * b ** 3
        trace_one = 8 * M * quadratic
        trace_total = Fraction(2 * b, 3) * trace_one
        assert trace_one == Fraction(8, 27) / a
        assert trace_total == Fraction(16, 81) / (a * a)
        rows.append({
            "depth": depth,
            "b": b,
            "a_at_R_one": str(a),
            "coefficient_squared": str(coefficient_squared),
            "quadratic_lower_bound_per_vector": str(quadratic),
            "trace_lower_bound_per_selected_slice": str(trace_one),
            "total_trace_budget_lower_bound": str(trace_total),
        })
    assert [r["total_trace_budget_lower_bound"] for r in rows] == ["16", "144", "1296", "11664"]
    return rows


def main():
    data = {
        "scope": "Finite exact replay; the accompanying analytic proof establishes arbitrary blocking depth.",
        "paths": check_paths(),
        "phases": check_phases(),
        "trace_budget_cases": check_budgets(),
        "conclusion": "No pointwise spatial-slice-local positive Gram majorant with cutoff-uniform trace budget can dominate the actual hierarchical row on all compact gauge fields.",
        "excluded_conclusion": "This does not rule out C14 under the integrated physical gauge law.",
    }
    target = Path(__file__).with_name("hierarchical_majorant_certificate.json")
    target.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({
        "actual_nested_paths_checked": data["paths"]["actual_paths_checked"],
        "phase_differences_checked": data["phases"]["all_phase_differences_checked"],
        "orthonormal_test_vectors": data["phases"]["orthonormal_full_field_test_vectors"],
        "full_source_output_dimension": 12,
        "trace_budget_lower_bounds_at_R_one": [r["total_trace_budget_lower_bound"] for r in data["trace_budget_cases"]],
        "certificate": target.name,
    }, indent=2))


if __name__ == "__main__":
    main()
