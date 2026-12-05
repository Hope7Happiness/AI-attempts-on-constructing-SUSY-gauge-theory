"""Exact real Jacobian minors and spatial-wave Schur coefficients."""

from itertools import product

import sympy as sp


def matrices():
    imaginary = sp.I
    pauli = [
        sp.Matrix([[0, 1], [1, 0]]),
        sp.Matrix([[0, -imaginary], [imaginary, 0]]),
        sp.diag(1, -1),
    ]
    color = [
        sp.Matrix(3, 3, lambda row, col: imaginary * sp.LeviCivita(axis, col, row))
        for axis in range(3)
    ]
    variation = [
        sp.kronecker_product(spin, generator)
        for spin, generator in product([-p for p in pauli] + [imaginary * sp.eye(2)], color)
    ]
    partner_matrix = sp.kronecker_product(sp.Matrix([[0, 1], [-1, 0]]), sp.eye(3))
    return pauli, color, variation, partner_matrix


def profiles():
    negative_weight = sp.Matrix([1, -sp.I, 0]) / sp.sqrt(2)
    neutral_color = sp.Matrix([0, 0, 1])
    right = {}
    left = {}
    for frequency in (1, 3):
        component = sp.I * sp.sqrt(3) * neutral_color / frequency
        right[frequency] = negative_weight.col_join(component)
        left[frequency] = negative_weight.col_join(-component)
    return right, left


def verify_jacobians(variation, partner_matrix, right, left):
    # Rows select real and imaginary components in the order printed in the note.
    tests = {
        0: ([("A", 1, 1), ("A", 3, 3)], [0, 1, 3], [0, 8, 11], -2 * sp.sqrt(6) / 3),
        2: ([("B", 1, 1), ("A", 1, 3), ("A", 3, 1)],
            list(range(6)), [0, 1, 6, 7, 8, 20], -32),
        4: ([("B", 1, 3), ("B", 3, 1)], list(range(4)), [6, 7, 9, 10], sp.Rational(64, 9)),
        6: ([("B", 3, 3)], [0, 1], [6, 7], sp.Rational(2, 3)),
    }
    total = 0
    for frequency, (outputs, rows, columns, determinant) in tests.items():
        jacobian = []
        for entry, p, q in outputs:
            signed_frequency = p - q if entry == "A" else p + q
            assert abs(signed_frequency) == frequency
            w = right[q] if entry == "A" else partner_matrix * right[q].conjugate()
            entries = [sp.simplify((left[p].H * matrix * w)[0]) for matrix in variation]
            if frequency:
                entries += [sp.I * sp.sign(signed_frequency) * value for value in entries]
            jacobian.extend([[sp.re(value) for value in entries], [sp.im(value) for value in entries]])
        jacobian = sp.Matrix(jacobian)
        assert jacobian.rank() == len(rows)
        assert sp.simplify(jacobian.extract(rows, columns).det() - determinant) == 0
        if frequency == 0:
            assert jacobian[0, :] == jacobian[2, :]
        total += len(rows)
    assert total == 15


def verify_spatial_schur(pauli, color, variation, right, left):
    axial_spatial = sp.sqrt(sp.Rational(3, 2)) * sum(
        (sp.kronecker_product(pauli[i], color[i]) for i in (0, 1)), start=sp.zeros(6)
    )
    momentum_matrix = sp.kronecker_product(pauli[2], sp.eye(3))
    for sign in (1, -1):
        positive = (variation[0] - sign * sp.I * variation[3]) / 2
        negative = positive.H
        coefficients = []
        for p in (1, 3):
            axial = axial_spatial + sp.I * sp.kronecker_product(sp.eye(2), p * sp.eye(3) + 4 * color[2])
            assert (axial * right[p]).is_zero_matrix and (axial.H * left[p]).is_zero_matrix
            schur = -(
                negative * (axial - 2 * momentum_matrix).inv() * positive
                + positive * (axial + 2 * momentum_matrix).inv() * negative
            )
            coefficients.append(sp.simplify((left[p].H * schur * right[p])[0]))
        assert coefficients == [
            sign * sp.Rational(59, 290) - sp.I / 116,
            -sign * sp.Rational(43, 1590) + 13 * sp.I / 212,
        ]
        assert sp.re(coefficients[0] - coefficients[1]) == sign * sp.Rational(5314, 23055)


def verify_axial_displacements():
    spacing, spatial_fourth, temporal_fourth = sp.symbols("e x y")
    modulus = sp.Poly(spacing**7, spacing)

    def truncate(value):
        return sp.Poly(value, spacing).rem(modulus).as_expr()

    def trig(argument, odd):
        return truncate(sum(
            (-1)**(degree // 2) * truncate(argument**degree) / sp.factorial(degree)
            for degree in range(int(odd), 7, 2)
        ))

    def positive_root(value):
        target = sp.Poly(value, spacing)
        constant = sp.sqrt(target.nth(0))
        result = constant
        for degree in range(1, 7):
            residual = target.nth(degree) - sp.Poly(result**2, spacing).nth(degree)
            result += spacing**degree * residual / (2 * constant)
        return truncate(result)

    # Phase-squared is (a_N / N)^2. Avoid a series expansion of a_N itself.
    phase_squared = spacing**2 * (
        sp.Rational(3, 2) - sp.Rational(7, 4)*spacing**2 + spatial_fourth*spacing**4
    )
    spatial_wilson = truncate(phase_squared/2 - phase_squared**2/24 + phase_squared**3/720)
    mixing_squared = truncate(2 * (phase_squared - phase_squared**2/3 + 2*phase_squared**3/45))
    temporal = 4 + temporal_fourth * spacing**4
    equations = []
    for frequency in (1, 3):
        phase = spacing * (frequency - temporal)
        free_phase = spacing * frequency
        left = spatial_wilson - trig(phase, False)
        right = 2 * spatial_wilson - trig(free_phase, False)
        upper = trig(phase, True)
        lower = -trig(free_phase, True)
        det_real = truncate(left * right - upper * lower + mixing_squared)
        det_imag = truncate(left * lower + right * upper)
        det_modulus = positive_root(truncate(det_real**2 + det_imag**2))
        norm = positive_root(truncate(
            left**2 + right**2 + upper**2 + lower**2 + 2*mixing_squared + 2*det_modulus
        ))
        polar_equation = truncate(
            (norm + left + right) * (det_modulus + det_real) + det_imag * (upper + lower)
        )
        equations.append(sp.Poly(polar_equation, spacing))
    expected = [
        (128*spatial_fourth - 64*temporal_fourth - 443)/32,
        (128*spatial_fourth - 192*temporal_fourth - 1019)/32,
    ]
    for equation, leading in zip(equations, expected):
        assert equation == sp.Poly(leading * spacing**6, spacing)
    solution = sp.solve(expected, (spatial_fourth, temporal_fourth))
    assert solution == {spatial_fourth: sp.Rational(155, 128), temporal_fourth: -sp.Rational(9, 2)}


if __name__ == "__main__":
    pauli, color, variation, partner = matrices()
    right, left = profiles()
    verify_jacobians(variation, partner, right, left)
    verify_spatial_schur(pauli, color, variation, right, left)
    verify_axial_displacements()
    print("PASS: Fourier ranks 3,6,4,2; spatial Schur +/-5314/23055; axial quartic shifts 155/128,-9/2")
