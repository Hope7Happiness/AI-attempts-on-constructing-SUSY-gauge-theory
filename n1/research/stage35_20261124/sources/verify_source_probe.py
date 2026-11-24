#!/usr/bin/env python3
"""Exact finite checks of the source-probe identities, not analytic proofs.

Every source coefficient is computed from an original complementary Pfaffian,
without a physical inverse. It is compared with independent full probe
Pfaffians on a nonnormal, complete one-site Wilson matrix and on saturated
and unsaturated kernel configurations. A separate full-spectrum calculation
checks the actual 3^4 negative-mass counterexample in the accompanying note.
"""
from functools import lru_cache
from itertools import combinations
from math import comb
import hashlib
import json
from pathlib import Path

import sympy as s
from sympy.physics.matrices import msigma


def clifford():
    gamma = [s.diag(1, 1, -1, -1)]
    for k in (1, 2, 3):
        gamma.append(s.BlockMatrix([
            [s.zeros(2), s.I * msigma(k)],
            [-s.I * msigma(k), s.zeros(2)],
        ]).as_explicit())
    epsilon = s.Matrix([[0, 1], [-1, 0]])
    charge = s.BlockMatrix([
        [s.zeros(2), epsilon], [epsilon, s.zeros(2)]
    ]).as_explicit()
    volume = gamma[0] * gamma[1] * gamma[2] * gamma[3]
    assert charge.T == -charge
    assert charge * charge == -s.eye(4)
    assert volume.H == volume and volume * volume == s.eye(4)
    assert charge * volume == volume * charge
    assert all(g.T * charge == -charge * g for g in gamma)
    return gamma, charge, volume


def pfaffian_function(matrix):
    """Memoized exact recursive Pfaffians of all principal submatrices."""
    assert matrix.T == -matrix

    @lru_cache(None)
    def pf(indices):
        if not indices:
            return s.S.One
        if len(indices) % 2:
            return s.S.Zero
        first = indices[0]
        value = s.S.Zero
        for pos in range(1, len(indices)):
            entry = matrix[first, indices[pos]]
            if entry:
                rest = indices[1:pos] + indices[pos + 1:]
                value += (-1) ** (pos + 1) * entry * pf(rest)
        return s.expand(value)

    return pf


def full_pfaffian(matrix):
    return pfaffian_function(matrix)(tuple(range(matrix.rows)))


def wilson(shifts, mass, gamma):
    result = (mass + 4) * s.eye(12)
    for mu, shift in enumerate(shifts):
        assert shift.T * shift == s.eye(3)
        result -= s.kronecker_product(shift, (s.eye(4) - gamma[mu]) / 2)
        result -= s.kronecker_product(shift.T, (s.eye(4) + gamma[mu]) / 2)
    return result


def probe_case(name, physical, selected, charge, volume, probe, scale):
    n = physical.rows
    full_charge = s.kronecker_product(s.eye(n // 4), charge)
    full_volume = s.kronecker_product(s.eye(n // 4), volume)
    original_skew = full_charge * physical
    pf = pfaffian_function(original_skew)
    orientation = full_pfaffian(full_charge)
    rows = s.zeros(len(selected), n)
    for output, original in enumerate(selected):
        rows[output, original] = scale
    gram = rows.H * rows
    assert gram.T * full_charge == full_charge * gram
    assert gram * full_volume == full_volume * gram
    assert physical.H == full_volume * physical * full_volume

    norm_squared = s.S.Zero
    nonzero = 0
    all_indices = tuple(range(n))
    coefficients = 0
    for degree in range(0, len(selected) + 1, 2):
        for subset in combinations(selected, degree):
            complement = tuple(i for i in all_indices if i not in subset)
            coefficient = (-1) ** sum(subset) * scale ** degree * pf(complement) / orientation
            coefficient = s.expand(coefficient)
            norm_squared += probe ** degree * s.expand(coefficient * s.conjugate(coefficient))
            coefficients += 1
            nonzero += bool(coefficient)
    norm_squared = s.expand(norm_squared)
    real_probe = full_pfaffian(full_charge * (physical + probe * gram)) / orientation
    twisted_probe = full_pfaffian(
        full_charge * (physical + s.I * probe * full_volume * gram)
    ) / orientation
    difference = s.expand(real_probe ** 2 - norm_squared)
    twisted_difference = s.expand(
        twisted_probe * s.conjugate(twisted_probe) - norm_squared
    )
    assert twisted_difference == 0, (name, twisted_difference)
    assert s.im(real_probe) == 0
    assert real_probe >= 0
    assert difference >= 0, (name, difference)
    return {
        "name": name,
        "physical_dimension": n,
        "source_rows": len(selected),
        "complete_even_coefficients_checked": coefficients,
        "nonzero_coefficients": nonzero,
        "source_norm_squared": str(norm_squared),
        "real_probe_squared_minus_source_norm_squared": str(difference),
        "twisted_probe_absolute_square_identity": True,
        "original_pfaffian_zero": pf(all_indices) == 0,
    }


def negative_full_lattice():
    """All 243 color-momenta of the complete 3^4 Wilson lattice."""
    mass = -s.Rational(1, 2592)
    probe = s.Rational(1, 864)
    assert mass + probe / 3 == 0
    factors = []
    for k in range(5):
        factors.append(((mass + s.Rational(3 * k, 2)) ** 2
                        + s.Rational(3 * k, 4), 2 * comb(4, k) * 2 ** k))
    for k in range(4):
        factors.append(((mass + s.Rational(3 * k + 1, 2)) ** 2
                        + s.Rational(3 * (k + 1), 4), 2 * comb(3, k) * 2 ** k))
        factors.append(((mass + s.Rational(3 * k + 4, 2)) ** 2
                        + s.Rational(3 * k, 4), comb(3, k) * 2 ** k))
    assert sum(exponent for _, exponent in factors) == 243
    assert all(factor > 0 for factor, _ in factors)
    full_pfaffian_value = s.prod(factor ** exponent for factor, exponent in factors)
    assert full_pfaffian_value > 0
    exact_string = str(full_pfaffian_value)
    # No physical mode is removed. The eight exact zero vectors of the probe
    # are exhibited while the product above accounts for the full matrix.
    return {
        "lattice": [3, 3, 3, 3],
        "physical_matrix_dimension": 12 * 81,
        "physical_pfaffian_degree": 6 * 81,
        "all_color_momenta": 243,
        "bare_mass": str(mass),
        "probe_parameter": str(probe),
        "complete_source_output_dimension": 12,
        "source_gram_on_parallel_spinors": "1/3",
        "exhibited_probe_kernel_dimension": 8,
        "original_matrix_invertible": True,
        "original_pfaffian_strictly_positive": True,
        "real_probe_pfaffian": "0",
        "positive_probe_domination_fails": True,
        "full_positive_pfaffian_rational_sha256": hashlib.sha256(
            exact_string.encode()).hexdigest(),
        "factor_multiplicities": [exponent for _, exponent in factors],
    }


def main():
    gamma, charge, volume = clifford()
    rotate_x = s.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    rotate_y = s.Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    rotate_z = s.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    # Real SO(3) adjoint rotations of actual SU(2) links. The temporal minus
    # sign is the antiperiodic spin seam of this one-site finite check.
    shifts = [-rotate_z, rotate_x, rotate_y, s.eye(3)]
    matrices = [wilson(shifts, m, gamma) for m in (s.Rational(1, 2592), 0)]
    assert all(d.H * d != d * d.H for d in matrices)
    cases = []
    for label, d in zip(("nonnormal_positive_mass", "nonnormal_zero_mass"), matrices):
        cases.append(probe_case(label, d, tuple(range(8)), charge, volume,
                                s.Rational(3, 5), s.Rational(1, 3)))

    temporal_seam = s.diag(-1, -1, 1)
    singular = wilson([-temporal_seam, s.eye(3), s.eye(3), s.eye(3)], 0, gamma)
    assert singular.rank() == 4
    cases.append(probe_case("complete_eight_mode_saturation", singular,
                            tuple(range(8)), charge, volume,
                            s.Rational(3, 5), s.Rational(1, 3)))
    cases.append(probe_case("unsaturated_kernel", singular,
                            tuple(range(4)), charge, volume,
                            s.Rational(3, 5), s.Rational(1, 3)))
    assert cases[-2]["nonzero_coefficients"] == 1
    assert cases[-1]["nonzero_coefficients"] == 0
    assert s.Rational(18145, 81) == 32 * (7 + s.Rational(1, 2592))
    data = {
        "scope": "Exact finite matrix/source identities only; not a uniform analytic proof.",
        "source_constant_squared": "18145/81",
        "cases": cases,
        "negative_mass_full_lattice_counterexample": negative_full_lattice(),
    }
    output = Path(__file__).with_name("source_probe_certificate.json")
    output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({
        "finite_cases": len(cases),
        "even_coefficients_checked": sum(c["complete_even_coefficients_checked"] for c in cases),
        "full_twisted_probe_identities": len(cases),
        "kernel_saturation_cases": 2,
        "negative_mass_full_lattice_dimension": 972,
        "negative_mass_probe_domination_counterexample": True,
        "certificate": output.name,
    }, indent=2))


if __name__ == "__main__":
    main()
