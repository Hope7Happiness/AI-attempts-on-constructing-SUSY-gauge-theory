#!/usr/bin/env python3
"""Exact finite checks of the terminal covariance/mass-removal composition.

Human operator Li Botao. Checker: ChatGPT GPT-6 Astra Pro.
The Gaussian fixtures retain all 16 fine and all 8 terminal coordinates.
They are finite charge-compatible algebra checks, not SU(2) gauge integrals.
The quaternion path fixtures check the original hierarchical source words.
Only integers and Fraction arithmetic are used.
"""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import combinations, product
import json
from pathlib import Path


COUNTS = Counter()


def check(value, group):
    if not value:
        raise AssertionError(group)
    COUNTS[group] += 1


def zero(n, m=None):
    return [[F(0) for _ in range(n if m is None else m)] for _ in range(n)]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(a, s):
    return [[s * x for x in row] for row in a]


def multiply(a, b):
    bt = transpose(b)
    return [[sum((x * y for x, y in zip(row, col)), F(0))
             for col in bt] for row in a]


def kron(a, b):
    return [[a[i][j] * b[k][l]
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def inverse(a):
    n = len(a)
    out = [row[:] + identity(n)[i] for i, row in enumerate(a)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if out[j][i])
        out[i], out[pivot] = out[pivot], out[i]
        value = out[i][i]
        out[i] = [x / value for x in out[i]]
        for j in range(n):
            if j != i and out[j][i]:
                value = out[j][i]
                out[j] = [x - value * y for x, y in zip(out[j], out[i])]
    return [row[n:] for row in out]


def determinant(a):
    out = [row[:] for row in a]
    value = F(1)
    for i in range(len(a)):
        candidates = [j for j in range(i, len(a)) if out[j][i]]
        if not candidates:
            return F(0)
        pivot = candidates[0]
        if pivot != i:
            out[i], out[pivot] = out[pivot], out[i]
            value = -value
        diagonal = out[i][i]
        value *= diagonal
        for j in range(i + 1, len(a)):
            if out[j][i]:
                ratio = out[j][i] / diagonal
                for k in range(i + 1, len(a)):
                    out[j][k] -= ratio * out[i][k]
    return value


def pfaffian(a):
    n = len(a)
    if n % 2:
        return F(0)
    out = [row[:] for row in a]
    value = F(1)
    for p in range(0, n, 2):
        candidates = [j for j in range(p + 1, n) if out[p][j]]
        if not candidates:
            return F(0)
        pivot = candidates[0]
        if pivot != p + 1:
            out[p + 1], out[pivot] = out[pivot], out[p + 1]
            for row in out:
                row[p + 1], row[pivot] = row[pivot], row[p + 1]
            value = -value
        diagonal = out[p][p + 1]
        value *= diagonal
        for i in range(p + 2, n):
            for j in range(i + 1, n):
                out[i][j] -= (
                    out[p][i] * out[p + 1][j]
                    - out[p][j] * out[p + 1][i]
                ) / diagonal
                out[j][i] = -out[i][j]
    return value


def principal(a, indices):
    return [[a[i][j] for j in indices] for i in indices]


def inserted_coefficient(a, inserted):
    complement = [i for i in range(len(a)) if i not in inserted]
    sign = (-1) ** sum(value - order for order, value in enumerate(inserted))
    return sign * pfaffian(principal(a, complement))


ONE = (1, 0, 0, 0)
QUATERNIONS = (
    ONE, (-1, 0, 0, 0), (0, 1, 0, 0), (0, -1, 0, 0),
    (0, 0, 1, 0), (0, 0, -1, 0), (0, 0, 0, 1), (0, 0, 0, -1),
)


def qmul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a * e - b * f - c * g - d * h,
            a * f + b * e + c * h - d * g,
            a * g - b * h + c * e + d * f,
            a * h + b * g - c * f + d * e)


def qinv(x):
    return (x[0], -x[1], -x[2], -x[3])


def step(x, mu, amount=1):
    return tuple(v + (amount if i == mu else 0) for i, v in enumerate(x))


def frame(x):
    if all(v % 3 == 0 for v in x):
        return ONE
    return QUATERNIONS[(sum((i + 2) * v for i, v in enumerate(x)) + 3) % 8]


def coarse(x, mu):
    return QUATERNIONS[(2 * mu + sum((i + 1) * v for i, v in enumerate(x)) + 2) % 8]


def fine_link(x, mu, hard_choice):
    offsets = tuple(v % 3 for v in x)
    cell = tuple(v // 3 for v in x)
    is_tree = offsets[mu] < 2 and all(offsets[i] == 0 for i in range(mu + 1, 4))
    is_solved = offsets[mu] == 2 and all(offsets[i] == 0 for i in range(4) if i != mu)
    if is_tree:
        value = ONE
    elif is_solved:
        value = coarse(cell, mu)
    else:
        value = QUATERNIONS[
            (sum((i + 1) * v for i, v in enumerate(x)) + 3 * mu + 2 * hard_choice + 1) % 8
        ]
    return qmul(qmul(frame(x), value), qinv(frame(step(x, mu))))


def axial_path(start, end):
    current = start
    word = []
    for mu in range(4):
        while current[mu] < end[mu]:
            word.append((current, mu))
            current = step(current, mu)
    return word


def hierarchical_path(b, end):
    if b == 1:
        return []
    cell = tuple(v // 3 for v in end)
    word = []
    for x, mu in hierarchical_path(b // 3, cell):
        x = tuple(3 * v for v in x)
        for offset in range(3):
            word.append((step(x, mu, offset), mu))
    root = tuple(3 * v for v in cell)
    return word + axial_path(root, end)


def word_value(word, getter):
    value = ONE
    for x, mu in word:
        value = qmul(value, getter(x, mu))
    return value


def check_hierarchy():
    negative_controls = 0
    for b in (3, 9):
        profile_squared_sum = F(0)
        coefficient = F(1)
        width = b
        while width > 1:
            coefficient *= F(1, 9)
            width //= 3
        for x in product(range(b), repeat=4):
            word = hierarchical_path(b, x)
            first = word_value(word, lambda y, mu: fine_link(y, mu, 0))
            second = word_value(word, lambda y, mu: fine_link(y, mu, 1))
            check(first == second, "hierarchical_same_coarse_and_frames")
            cell = tuple(v // 3 for v in x)
            upper = word_value(hierarchical_path(b // 3, cell), coarse)
            expected = qmul(upper, qinv(frame(x)))
            check(first == expected, "direct_fine_word_equals_nested_average")
            check(sum(v * v for v in first) == 1, "full_adjoint_transport_is_unitary")
            profile_squared_sum += coefficient ** 2
            axial = axial_path((0, 0, 0, 0), x)
            if word_value(axial, lambda y, mu: fine_link(y, mu, 0)) != \
                    word_value(axial, lambda y, mu: fine_link(y, mu, 1)):
                negative_controls += 1
        check(coefficient == F(1, b ** 2), "hierarchical_coefficient")
        check(profile_squared_sum == 1, "deterministic_profile_squared_sum")
    check(negative_controls > 0, "replacement_axial_path_negative_control")
    # The distinct reviewer supplied this witness to check that the
    # discrepancy is visible in the original adjoint representation.
    witness = axial_path((0, 0, 0, 0), (0, 0, 1, 3))
    first = word_value(witness, lambda y, mu: fine_link(y, mu, 0))
    second = word_value(witness, lambda y, mu: fine_link(y, mu, 1))
    check(first == (0, 1, 0, 0) and second == (-1, 0, 0, 0)
          and first != tuple(-v for v in second),
          "adjoint_visible_axial_path_negative_control")
    for b in (3, 9, 27, 81):
        for x in ((0, 0, 0, 0), (b - 1,) * 4, (b // 2, b - 1, 1, 2)):
            word = hierarchical_path(b, x)
            check(
                word_value(word, lambda y, mu: fine_link(y, mu, 0))
                == word_value(word, lambda y, mu: fine_link(y, mu, 1)),
                "additional_hierarchical_depths",
            )
    return {"all_sites_at_widths": [3, 9],
            "full_words_checked": 3 ** 4 + 9 ** 4,
            "replacement_axial_path_failures": negative_controls}


def check_gaussians():
    J = [[F(0), F(1)], [F(-1), F(0)]]
    C4 = zero(4)
    C4[0][1], C4[1][0] = F(1), F(-1)
    C4[2][3], C4[3][2] = F(-1), F(1)
    gamma4 = zero(4)
    for i in range(2):
        gamma4[i][i + 2] = gamma4[i + 2][i] = F(1)
    J4 = zero(4)
    for offset in (0, 2):
        J4[offset][offset + 1] = F(1)
        J4[offset + 1][offset] = F(-1)
    C_fine, C_terminal = kron(C4, identity(4)), kron(C4, identity(2))
    Q = kron(identity(4), [
        [F(3, 5), F(4, 5), F(0), F(0)],
        [F(0), F(0), F(3, 5), F(4, 5)],
    ])
    check(multiply(Q, transpose(Q)) == identity(8), "complete_coisometry")
    check(multiply(Q, C_fine) == multiply(C_terminal, Q), "charge_compatibility")
    check(pfaffian(C_fine) == pfaffian(C_terminal) == 1, "full_Berezin_orientation")
    X = kron(gamma4, J4)
    cayley = scale(add(identity(16), scale(X, F(-3, 4))), F(16, 25))
    kernel = kron(identity(4), [
        [F(0), F(0), F(0), F(0)],
        [F(0), F(1), F(0), F(0)],
        [F(0), F(0), F(1), F(0)],
        [F(0), F(0), F(0), F(1)],
    ])
    fixtures = [
        ("circle", cayley, F(1, 4), 9),
        ("circle", cayley, F(1, 4), 81),
        ("unit", identity(16), F(1), 9),
        ("zero_at_positive_mass", zero(16), F(1, 4), 9),
        ("detected_kernel", kernel, F(0), 9),
        ("detected_kernel", kernel, F(0), 81),
        ("undetected_kernel", zero(16), F(0), 9),
    ]
    recorded = []
    extracted_contractions = {}
    for name, D, m, b in fixtures:
        check(add(D, transpose(D)) == scale(multiply(transpose(D), D), 2),
              "complete_circle_identity")
        D_m = add(scale(identity(16), m), scale(D, 1 - m))
        c_b = F(b - 1, 2 * b)
        root_b = 3 if b == 9 else 9
        fine_block = multiply(C_fine, add(
            D_m, scale(multiply(transpose(Q), Q), 1 / (b * c_b))))
        cross = scale(multiply(transpose(Q), C_terminal), -1 / (root_b * c_b))
        terminal_block = scale(C_terminal, 1 / c_b)
        full = [fine_block[i] + cross[i] for i in range(16)]
        full += [scale(transpose(cross), -1)[i] + terminal_block[i] for i in range(8)]
        check(add(full, transpose(full)) == zero(24), "complete_joint_skew_form")
        p_m = pfaffian(multiply(C_fine, D_m))
        check(c_b ** 4 * pfaffian(full) == p_m, "all_terminal_variables_reintegrated")
        top = c_b ** 4 * pfaffian(fine_block)
        check(top >= 0, "oriented_complete_top")
        covariance = None
        if m > 0:
            covariance = add(scale(identity(8), c_b), scale(
                multiply(multiply(Q, inverse(D_m)), transpose(Q)), F(1, b)))
            # Ordered field insertions use -G C^{-1}=G C here.
            # Left-placed odd sources use +G C^{-1}, the negative matrix.
            contraction = multiply(covariance, C_terminal)
            left_source_covariance = scale(contraction, -1)
            check((top / p_m) ** 2 == determinant(covariance),
                  "finite_rank_full_determinant_identity")
            check((c_b + F(1, b)) ** 4 <= top / p_m
                  <= (c_b + 1 / (b * m)) ** 4,
                  "both_terminal_contact_bounds")
            if m == 1:
                check(top / p_m == (c_b + F(1, b)) ** 4,
                      "mass_one_contact_sharpness")
        coefficients = {}
        for degree in range(9):
            for rows in combinations(range(8), degree):
                inserted = tuple(16 + row for row in rows)
                value = c_b ** 4 * inserted_coefficient(full, inserted)
                coefficients[rows] = value
                if degree % 2:
                    check(value == 0, "all_odd_terminal_coefficients")
                elif m > 0:
                    check(value / p_m == pfaffian(principal(contraction, rows)),
                          "all_even_terminal_contacts")
                    source_order_sign = (-1) ** (degree * (degree - 1) // 2)
                    check(source_order_sign * value / p_m
                          == pfaffian(principal(left_source_covariance, rows)),
                          "all_left_source_sign_conversions")
                    check(abs(value / p_m) <= (c_b + 1 / (b * m)) ** (degree // 2),
                          "degree_by_degree_complete_Gram_bound")
        check(coefficients[tuple(range(8))] == top, "top_is_original_ordered_word")
        if m > 0:
            extracted = zero(8)
            for i, j in combinations(range(8), 2):
                extracted[i][j] = coefficients[(i, j)] / p_m
                extracted[j][i] = -extracted[i][j]
            extracted_contractions[(name, b)] = extracted
            nonzero_pair = next(value for rows, value in coefficients.items()
                                if len(rows) == 2 and value)
            check(-nonzero_pair != nonzero_pair, "left_source_sign_negative_control")
        if name == "detected_kernel":
            check(p_m == 0 and top > 0, "massless_saturated_kernel_retained")
            check(all(value == 0 for rows, value in coefficients.items() if len(rows) < 4),
                  "unsaturated_kernel_degrees_vanish")
            check(any(value != 0 for rows, value in coefficients.items() if len(rows) == 4),
                  "first_saturated_degree_present")
        if name == "undetected_kernel":
            check(all(value == 0 for value in coefficients.values()),
                  "undetected_kernel_not_divided_out")
        recorded.append({"field": name, "mass": str(m), "width": b,
                         "fine_coordinates": 16, "terminal_coordinates": 8,
                         "source_subwords": len(coefficients)})
    # Compare two complete joint integrals, not just the compressed formula.
    direct_difference = add(extracted_contractions[("circle", 9)],
                            scale(extracted_contractions[("unit", 9)], -1))
    D_m = add(scale(identity(16), F(1, 4)), scale(cayley, F(3, 4)))
    inverse_difference = add(inverse(D_m), scale(identity(16), -1))
    unscaled = multiply(multiply(multiply(Q, inverse_difference), transpose(Q)),
                        C_terminal)
    check(any(value for row in direct_difference for value in row),
          "nonzero_same_row_covariance_fixture")
    check(direct_difference == scale(unscaled, F(1, 9)),
          "original_contact_cancels_in_copy_difference")
    check(sum(value ** 2 for row in direct_difference for value in row)
          == F(1, 81) * sum(value ** 2 for row in unscaled for value in row),
          "terminal_squared_dilation")
    return recorded


def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def check_mass_and_constants():
    for degree in (0, 2, 4, 6, 8):
        check((-1) ** (degree * (degree - 1) // 2) == (-1) ** (degree // 2),
              "source_field_permutation_parity")
    check(2048 * 3072 == 6291456, "covariance_constants")
    check(F(1, 2) * 2048 == 1024, "covariance_constants")
    check(F(1, 4) * 1024 == 256, "covariance_constants")
    check(F(6, 11) * F(88, 85) == F(48, 85), "covariance_constants")
    check(F(48, 85) * 256 == F(12288, 85), "covariance_constants")
    check(12288 * 3072 == 37748736, "covariance_constants")
    check(F(25, 144) > F(24, 144), "strict_complete_contact_budget")
    phases = ((F(1), F(0)), (F(-1), F(0)), (F(0), F(1)),
              (F(3, 5), F(4, 5)), (F(-3, 5), F(4, 5)))
    eigenvalues = (
        ((F(0), F(0)), F(0)), ((F(1), F(0)), F(1)),
        ((F(16, 25), F(12, 25)), F(4, 5)),
        ((F(16, 25), F(-12, 25)), F(4, 5)),
        ((F(9, 25), F(12, 25)), F(3, 5)),
    )
    for V in (1, 2, 7, 81):
        check((1 + F(1, 6 * V)) ** (6 * V) < 3,
              "whole_spectrum_perturbation_factor")
        for beta in (1, 2, 5):
            u, radius = F(1, beta), F(1, 6 * V * beta)
            for phase in phases:
                m = tuple(radius * part for part in phase)
                for z, sigma in eigenvalues:
                    delta = cmul(m, (1 - z[0], -z[1]))
                    shifted = (z[0] + delta[0], z[1] + delta[1])
                    check(sum(v * v for v in shifted) <= (sigma + radius) ** 2,
                          "complex_mass_singular_value_bound")
                    check((sigma + radius)
                          <= max(sigma, u) * (1 + F(1, 6 * V)),
                          "complete_clipped_pair_bound")
            for relative_mass in (F(0), F(1, 8), F(1, 4), F(1, 2)):
                m = radius * relative_mass
                check(3 * relative_mass / (1 - relative_mass)
                      <= 36 * V * beta * m, "Cauchy_tail_constant")
                for R in (F(1), F(3, 2), F(2), F(7)):
                    check(36 * V * beta * m * R * (1 + R)
                          <= 72 * V * beta * m * R ** 2,
                          "same_sea_and_source_normalization")
    for j in (1, 2, 3):
        N, b = 32 * 3 ** j, 3 ** j
        V = N ** 4
        for beta in (F(1), F(3), F(11, 2)):
            for exponential in (F(1), F(1, 2), F(1, 7)):
                m = exponential ** 3 / (72 * V * beta)
                check(m <= F(1, 12 * V) / beta, "mass_window_in_Cauchy_disk")
                check(72 * V * beta * m / exponential ** 2 == exponential,
                      "mass_window_error")
                check(b * m == exponential ** 3 / (2304 * N ** 3 * beta),
                      "exact_nonoverlap_with_massive_window")
    for j in (1, 2, 3):
        b, beta = 3 ** (6 * j), 2 ** 24
        m = F(1, 2 * 3 ** j)
        check(b ** 2 * beta * m ** 12 == 2 ** 12,
              "terminal_covariance_window")


def main():
    hierarchy = check_hierarchy()
    gaussians = check_gaussians()
    check_mass_and_constants()
    result = {
        "result": "PASS",
        "arithmetic": "integer and Fraction",
        "assertions": sum(COUNTS.values()),
        "assertions_by_group": dict(sorted(COUNTS.items())),
        "hierarchical_path_fixtures": hierarchy,
        "complete_Gaussian_fixtures": gaussians,
        "scope": (
            "Exact finite path, full Gaussian/contact, complex-mass scalar, "
            "and constant checks only. No gauge-integral, massless normalization, "
            "continuum, or score claim."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
