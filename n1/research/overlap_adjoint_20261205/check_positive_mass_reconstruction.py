"""Exact undivided ordinary-source reconstruction from strictly positive masses.
Input main 375cd9b871d9420c86109e169a6b32a24b8e8e0d. Requires SymPy.
The rational overlap fixtures retain all four spin components.
"""
from functools import cache

import sympy as sp


def principal_pfaffians(matrix):
    """Ordered Pfaffians as functions of the bit mask of retained coordinates."""
    assert matrix.T == -matrix

    @cache
    def pf(mask):
        if mask == 0:
            return sp.Integer(1)
        if mask.bit_count() % 2:
            return sp.Integer(0)
        first = mask & -mask
        i = first.bit_length() - 1
        remaining = mask ^ first
        scan = remaining
        total = sp.Integer(0)
        sign = 1
        while scan:
            next_bit = scan & -scan
            j = next_bit.bit_length() - 1
            if matrix[i, j]:
                total += sign * matrix[i, j] * pf(remaining ^ next_bit)
            sign = -sign
            scan ^= next_bit
        return total

    return pf


def full_pf(matrix):
    return principal_pfaffians(matrix)((1 << matrix.rows) - 1)


def wedge_sign(left, right):
    inversions = sum((right & ((1 << i) - 1)).bit_count()
                     for i in range(left.bit_length()) if left & (1 << i))
    return (-1)**inversions


def multiply_forms(left, right):
    result = [sp.Integer(0)] * len(left)
    for mask, value in enumerate(left):
        if not value:
            continue
        for other, coefficient in enumerate(right):
            if coefficient and not mask & other:
                result[mask | other] += wedge_sign(mask, other) * value * coefficient
    return result


def reflected_coefficients(positive, mass, contact, grading, charge):
    """Use just the positive-mass ordinary-source polynomial and known contacts."""
    scale_squared = -(1 + mass) / (1 - mass)
    contact_pf = principal_pfaffians(2 * contact * charge.inv() / (1 - mass))
    factors = [contact_pf(mask) for mask in range(len(positive))]
    rotated = []
    for mask, coefficient in enumerate(positive):
        degree = mask.bit_count()
        if degree % 2:
            assert coefficient == 0
        chirality_sign = sp.prod(grading[i, i] for i in range(grading.rows)
                                 if mask & (1 << i))
        rotated.append(coefficient * scale_squared**(degree // 2) * chirality_sign)
    return multiply_forms(factors, rotated)


def fixture(zero_orbitals, row, reverse_orientation):
    eps = sp.Matrix([[0, 1], [-1, 0]])
    spin_charge = sp.diag(-eps, eps)
    spin_grading = sp.diag(1, 1, -1, -1)
    gamma_time = sp.Matrix.vstack(sp.zeros(2).row_join(sp.eye(2)),
                                  sp.eye(2).row_join(sp.zeros(2)))
    rotation = sp.zeros(4)
    for left, right, value in ((0, 1, sp.Rational(3, 2)), (2, 3, sp.Rational(4, 3))):
        if not {left, right}.intersection(zero_orbitals):
            rotation[left, right], rotation[right, left] = value, -value
    fine = (sp.eye(16) + sp.kronecker_product(gamma_time, rotation)).inv()
    fine *= sp.kronecker_product(sp.eye(4), sp.diag(*(int(i not in zero_orbitals)
                                                     for i in range(4))))
    charge = sp.kronecker_product(spin_charge, sp.eye(4))
    grading = sp.kronecker_product(spin_grading, sp.eye(4))
    q = sp.kronecker_product(sp.eye(4), row)
    # Swap fine labels in every fixture. The denominator Pf(C) is now negative.
    permutation = sp.eye(16)
    permutation.row_swap(0, 1)
    fine = permutation * fine * permutation.T
    charge = permutation * charge * permutation.T
    grading = permutation * grading * permutation.T
    q = q * permutation.T
    coarse_charge = sp.kronecker_product(spin_charge, sp.eye(row.rows))
    coarse_grading = sp.kronecker_product(spin_grading, sp.eye(row.rows))
    if reverse_orientation:
        terminal = sp.eye(q.rows)
        terminal.row_swap(0, 1)
        q = terminal * q
        coarse_charge = terminal * coarse_charge * terminal.T
        coarse_grading = terminal * coarse_grading * terminal.T
    assert full_pf(charge) == -1
    assert q * q.T == sp.eye(q.rows)
    assert q * charge.inv() * q.T == coarse_charge.inv()
    assert q * grading == coarse_grading * q
    assert fine.T == grading * fine * grading and fine.T * charge == charge * fine
    assert fine + fine.T == 2 * fine.T * fine
    return fine, charge, q, coarse_charge, coarse_grading


def direct_zero(case, width):
    """Undivided Berezin integral from the bordered skew form, no D inverse."""
    fine, charge, q, coarse_charge, _ = case
    bare = sp.Rational(width - 1, 2 * width)
    # Use unscaled real mixed rows and replace eta by eta/sqrt(b) afterwards.
    # In the order (lambda,eta), the mixed entry is -Q.T for eta.T Q lambda.
    combined = (charge * fine).row_join(-q.T).col_join(
        q.row_join(width * bare * coarse_charge.inv()))
    pf = principal_pfaffians(combined)
    fine_mask = (1 << fine.rows) - 1
    orientation = full_pf(charge)
    return [pf(fine_mask | (mask << fine.rows)) /
            (orientation * width**(mask.bit_count() // 2))
            for mask in range(1 << q.rows)]


def regular_source(case, width, mass):
    fine, charge, q, coarse_charge, _ = case
    bare = sp.Rational(width - 1, 2 * width)
    massive = mass * sp.eye(fine.rows) + (1 - mass) * fine
    sea = full_pf(charge * massive) / full_pf(charge)
    assert sea > 0
    g = bare * sp.eye(q.rows) + q * massive.inv() * q.T / width
    coeff = principal_pfaffians(g * coarse_charge.inv())
    return sea, g, [sea * coeff(mask) for mask in range(1 << q.rows)]


def interpolate(nodes, values, at):
    weights = [sp.prod((at - y)/(x - y) for j, y in enumerate(nodes) if j != i)
               for i, x in enumerate(nodes)]
    return [sum(w*s for w, s in zip(weights, component)) for component in zip(*values)]


def check_case(case, width, masses, expected_kernel):
    fine, charge, q, coarse_charge, grading = case
    kernel = fine.nullspace()
    detected = sp.Matrix.hstack(*(q * v for v in kernel)).rank() if kernel else 0
    assert (len(kernel), detected) == expected_kernel
    target = direct_zero(case, width)
    assert all(not target[mask] for mask in range(len(target))
               if mask.bit_count() < len(kernel))
    if detected < len(kernel):
        assert not any(target)
    else:
        assert any(target[mask] for mask in range(len(target))
                   if mask.bit_count() == len(kernel))
    bare = sp.Rational(width - 1, 2 * width)
    contact = sp.Rational(width + 1, 2 * width)
    lifted = fine + q.T*q / (width * bare)
    physical_top = bare**(q.rows // 2) * full_pf(charge * lifted) / full_pf(charge)
    assert target[-1] == full_pf(coarse_charge.inv()) * physical_top
    assert bool(physical_top > 0) == (detected == len(kernel))

    positive_data = []
    even_data = []
    for mass in masses:
        sea, plus, positive = regular_source(case, width, mass)
        # Negative masses supply an independent audit oracle, never an input
        # to the reflection or the squared-mass interpolation.
        minus_sea, minus, oracle = regular_source(case, width, -mass)
        assert minus_sea == sea
        assert minus == (2*contact*sp.eye(q.rows) -
                         (1 + mass) * grading * plus * grading) / (1 - mass)
        reflected = reflected_coefficients(positive, mass, contact, grading, coarse_charge)
        assert reflected == oracle
        even_data.append([(a+b)/2 for a, b in zip(positive, reflected)])
        positive_data.append(positive)
    squares = [mass**2 for mass in masses[:-1]]
    assert interpolate(squares, even_data[:-1], 0) == target
    assert interpolate(squares, even_data[:-1], masses[-1]**2) == even_data[-1]
    return positive_data, target


def main():
    if not __debug__:
        raise RuntimeError("Run this exact checker with assertions enabled.")
    vector = sp.Matrix([1, 2, 2, 1])
    rows = (sp.eye(4) - 2*vector*vector.T / vector.dot(vector))[:2, :]
    partial = sp.Matrix([[sp.Rational(3, 5), 0, sp.Rational(4, 5), 0],
                         [0, 1, 0, 0]])
    # Degree in m is at most 8 for 16 fine coordinates. Reflection leaves
    # degree at most 4 in m^2. The final strictly positive mass is held out.
    masses = [sp.Rational(i, 7) for i in range(1, 7)]
    cases = [(fixture((), rows, False), (0, 0)),
             (fixture((3,), rows, False), (4, 4)),
             (fixture((2, 3), partial, False), (8, 4))]
    for width in (3, 9):
        outputs = [check_case(case, width, masses, dims) for case, dims in cases]
        oriented = fixture((3,), rows, True)
        assert full_pf(oriented[3].inv()) == -1
        check_case(oriented, width, masses, (4, 4))
        # Restore the nonnegative massive sea before averaging and reflecting
        # physical coefficients. A separate signed gauge spectator uses that
        # same sea denominator; it does not define a replacement measure.
        multiplicities = (2, 3, 5)
        _, _, _, coarse_charge, grading = cases[0][0]
        contact = sp.Rational(width + 1, 2 * width)
        vacuum = sum(weight * target[0] for weight, (_, target) in zip(multiplicities, outputs))
        assert vacuum > 0
        reconstructed_vacuum = None
        for spectator in ((1, 1, 1), (-3, 2, 4)):
            even = []
            for j, mass in enumerate(masses[:-1]):
                normalizer = sum(w * data[j][0] for w, (data, _) in zip(multiplicities, outputs))
                assert normalizer > 0
                normalized = [sum(w * mark * data[j][mask] for w, mark, (data, _) in
                                  zip(multiplicities, spectator, outputs)) / normalizer
                              for mask in range(1 << grading.rows)]
                physical = [normalizer * value for value in normalized]
                reflected = reflected_coefficients(physical, mass, contact, grading, coarse_charge)
                even.append([(a+b)/2 for a,b in zip(physical, reflected)])
            result = interpolate([m**2 for m in masses[:-1]], even, 0)
            expected = [sum(w * mark * target[i] for w, mark, (_, target) in
                            zip(multiplicities, spectator, outputs))
                        for i in range(len(result))]
            if spectator == (1, 1, 1):
                reconstructed_vacuum = result[0]
                assert reconstructed_vacuum == vacuum
            assert [value/reconstructed_vacuum for value in result] == [
                value/vacuum for value in expected]
    print('Passed all 256 ordered source slots in 8 exact fixture/width checks.')
    print('Checked six positive masses per case, five squared-mass nodes, and one held-out value.')
    print('Both kernel strata, Pfaffian orientations, contact top, and four integrated source checks passed.')


if __name__ == '__main__':
    main()
