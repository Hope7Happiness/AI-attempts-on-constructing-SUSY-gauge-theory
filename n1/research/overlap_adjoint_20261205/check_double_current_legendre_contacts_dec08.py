#!/usr/bin/env python3
"""Exact complete-source replay of the Dec 8 double-current contacts.

Every fixture retains its full exterior polynomial.  These are finite algebra
checks, not a simulation of the physical Haar integral or continuum estimates.
Only the frozen arithmetic engine is imported from the earlier work.
"""
from fractions import Fraction as F
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
ENGINE = HERE / "check_full_source_legendre_axial_dec07.py"
ENGINE_BYTES = ENGINE.read_bytes()
assert hashlib.sha1(b"blob " + str(len(ENGINE_BYTES)).encode() + b"\0" + ENGINE_BYTES).hexdigest() == "394152980e48d91ff013443d881c3150be2de82a"
SPEC = importlib.util.spec_from_file_location("double_contact_exterior", ENGINE)
E = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(E)
CHECKS = []


def check(statement, label):
    if not statement:
        raise AssertionError(label)
    CHECKS.append(label)


def as_sympy(value):
    return (sp.Rational(value[0].numerator, value[0].denominator)
            + sp.I * sp.Rational(value[1].numerator, value[1].denominator))


def inverse(poly, total):
    body = poly.get(0, E.ZERO)
    assert body != E.ZERO
    nilpotent = E.add(E.scale(poly, E.invq(body)), E.scalar(-1))
    answer, power = E.scalar(1), E.scalar(1)
    for _ in range(total + 1):
        power = E.scale(E.multiply(power, nilpotent), -1)
        if not power:
            break
        answer = E.add(answer, power)
    return E.scale(answer, E.invq(body))


def quotient(top, bottom, total):
    return E.multiply(top, inverse(bottom, total))


def keep_marks(poly, n, active=()):
    allowed = ((1 << n) - 1) | sum(1 << k for k in active)
    return {mask: value for mask, value in poly.items() if mask & ~allowed == 0}


def mark_body(poly, n):
    physical = (1 << n) - 1
    return {mask: value for mask, value in poly.items() if not mask & physical}


def linear_matrix(connected, n):
    return sp.Matrix(n, n, lambda i, j: as_sympy(
        E.derivative(E.derivative(connected, int(i)), int(j)).get(0, E.ZERO)))


def invert_mean(connected, n, total, label):
    variables = [E.basis(i) for i in range(total)]
    means = [E.derivative(connected, i) for i in range(n)]
    linear = linear_matrix(connected, n)
    inverse_linear = linear.inv()
    tail = [E.add(means[i], E.scale(E.matrix_apply(linear, variables[:n])[i], -1))
            for i in range(n)]
    images = E.matrix_apply(inverse_linear, variables[:n])
    for _ in range(total + 2):
        all_images = images + variables[n:]
        residual = [E.add(variables[i], E.scale(E.substitute(tail[i], all_images), -1))
                    for i in range(n)]
        new = E.matrix_apply(inverse_linear, residual)
        if new == images:
            break
        images = new
    all_images = images + variables[n:]
    check([E.substitute(p, all_images) for p in means] == variables[:n],
          label + ":full-inverse-composition")
    gamma_absolute = E.add(E.substitute(connected, all_images),
        E.scale(E.bilinear(images, sp.eye(n), variables[:n]), -1))
    check([E.derivative(gamma_absolute, i) for i in range(n)] == images,
          label + ":left-Legendre-sign")
    return images, gamma_absolute, means, linear


def ordered_insertion(poly, positions):
    result = poly
    for j in positions:
        result = E.derivative(result, j)
    return E.scale(result, (-1) ** (len(positions) * (len(positions) - 1) // 2))


def marked_from_insertions(n, insert, positions, label):
    result = {}
    for bits in range(1 << len(positions)):
        which = [j for j in range(len(positions)) if bits & (1 << j)]
        marks = E.scalar((-1) ** (len(which) * (len(which) - 1) // 2))
        word = []
        for j in which:
            marks = E.multiply(marks, E.basis(n + j))
            word.extend(positions[j])
        result = E.add(result, E.multiply(marks, insert(word)))
    check(result.get(0, E.ZERO) != E.ZERO, label + ":nonzero-scalar-body")
    return result


def pair_response(connected, n, total, active, label):
    # Mark 0 and mark 1 are differentiated. Other selected marks remain live.
    background = keep_marks(connected, n, active)
    eta, gamma, means, linear = invert_mean(background, n, total, label)
    images = eta + [E.basis(i) for i in range(n, total)]
    first = keep_marks(E.derivative(connected, n), n, active)
    second = keep_marks(E.derivative(connected, n + 1), n, active)
    raw = keep_marks(E.derivative(E.derivative(connected, n), n + 1), n, active)
    inverse_jacobian = [[E.derivative(eta[j], k) for k in range(n)] for j in range(n)]
    left = [E.substitute(E.derivative(first, j), images) for j in range(n)]
    right = [E.substitute(E.derivative(second, j), images) for j in range(n)]
    correction = E.add(*(E.multiply(E.multiply(left[j], inverse_jacobian[j][k]), right[k])
                         for j in range(n) for k in range(n)))
    predicted = E.add(E.substitute(raw, images), correction)
    for i in range(n):
        for k in range(n):
            value = E.add(*(E.multiply(
                E.substitute(E.derivative(means[i], j), images), inverse_jacobian[j][k])
                for j in range(n)))
            check(value == E.scalar(int(i == k)), label + f":Jacobian-inverse-{i}-{k}")
    return predicted, correction, eta, first, second, linear


def dadd(*values):
    return (E.add(*(x[0] for x in values)), E.add(*(x[1] for x in values)))


def dscale(value, factor):
    return E.scale(value[0], factor), E.scale(value[1], factor)


def dmultiply(left, right):
    return E.multiply(left[0], right[0]), E.add(
        E.multiply(left[1], right[0]), E.multiply(left[0], right[1]))


def dsubstitute(poly, images):
    out = ({}, {})
    for mask, coefficient in poly.items():
        word = E.scalar(coefficient), {}
        for j, image in enumerate(images):
            if mask & (1 << j):
                word = dmultiply(word, image)
        out = dadd(out, word)
    return out


def dcompose(poly, images):
    result = dsubstitute(poly[0], images)
    return result[0], E.add(result[1], E.substitute(poly[1], [x[0] for x in images]))


def dmatrix_apply(matrix, vector):
    return [dadd(*(dscale(vector[j], matrix[i, j]) for j in range(matrix.cols)))
            for i in range(matrix.rows)]


def even_gauge_inverse(connected, connected_gauge, n, total, label):
    variables = [(E.basis(i), {}) for i in range(total)]
    means = [(E.derivative(connected, i), E.derivative(connected_gauge, i)) for i in range(n)]
    linear = linear_matrix(connected, n)
    tail = [dadd(means[i], dscale(dmatrix_apply(linear, variables[:n])[i], -1))
            for i in range(n)]
    eta = dmatrix_apply(linear.inv(), variables[:n])
    for _ in range(2 * total + 3):
        all_images = eta + variables[n:]
        residual = [dadd(variables[i], dscale(dcompose(tail[i], all_images), -1))
                    for i in range(n)]
        new = dmatrix_apply(linear.inv(), residual)
        if new == eta:
            break
        eta = new
    all_images = eta + variables[n:]
    check([dcompose(p, all_images) for p in means] == variables[:n],
          label + ":even-gauge-full-inverse")
    gamma = dcompose((connected, connected_gauge), all_images)
    for image, variable in zip(eta, variables):
        gamma = dadd(gamma, dscale(dmultiply(image, variable), -1))
    check(gamma[1] == E.substitute(connected_gauge, [p[0] for p in all_images]),
          label + ":even-gauge-Legendre-envelope")
    return eta, gamma


def source_fixture(n, b, charged, triple=False):
    label = f"complete-n{n}-b{b}-charged{int(charged)}"
    charge = sp.diag(*([sp.Matrix([[0, 1], [-1, 0]])] * (n // 2)))
    swap = sp.zeros(n)
    for i in range(n // 2):
        swap[i, i + n // 2] = swap[i + n // 2, i] = 1
    fine = []
    for u, weight, gauge in [(sp.Rational(1, 2), sp.Rational(2, 5), -1),
                             (sp.Rational(3, 2), sp.Rational(2, 5), 2)]:
        fine.append((weight, gauge, E.full_source(charge * (sp.eye(n) + sp.I * u * swap).inv())))
    if charged:
        singular = E.full_source(charge * sp.diag(*([0] * 4 + [1] * (n - 4))))
        check(singular.get(0, E.ZERO) == E.ZERO, label + ":charged-vacuum-zero")
        check(singular.get(15) == E.ONE, label + ":charged-four-source-present")
        fine.append((sp.Rational(1, 5), 3, singular))
    variables = [E.basis(i) for i in range(n)]
    dilation = [E.scale(v, sp.Rational(1, int(sp.sqrt(b)))) for v in variables]
    noise = E.exp_nilpotent(E.scale(E.bilinear(variables, charge.inv(), variables),
                                  sp.Rational(b - 1, 4 * b)), n)

    def insert(word, gauge=False, include_singular=True):
        out = {}
        for weight, gv, poly in fine:
            if not include_singular and not poly.get(0):
                continue
            term = E.multiply(noise, E.substitute(ordered_insertion(poly, word), dilation))
            out = E.add(out, E.scale(term, weight * (gv if gauge else 1)))
        return out

    # Three-plus-one actually saturates the charged kernel; n=4 is also nonlinear.
    positions = [[0, 1, 2], [3]] if charged else [[0, 1, 2], [1, 2, 3]]
    if triple:
        positions.append([0, 2, 3])
    total = n + len(positions)
    z = marked_from_insertions(n, insert, positions, label)
    zt = marked_from_insertions(n, lambda word: insert(word, True), positions, label + ":gauge")
    body = z[0]
    connected = E.log_unit(E.scale(z, E.invq(body)), total)
    eta, gamma, _, _ = invert_mean(connected, n, total, label + ":all-marks")
    pair = keep_marks(E.derivative(E.derivative(gamma, n), n + 1), n)
    reverse = keep_marks(E.derivative(E.derivative(gamma, n + 1), n), n)
    check(pair == E.scale(reverse, -1), label + ":ordered-current-exchange")
    predicted, correction, _, _, _, _ = pair_response(connected, n, total, (), label + ":pair")
    check(pair == predicted, label + ":complete-second-mark-identity")
    check(bool(correction), label + ":inverse-source-exchange-nonzero")
    check(pair != E.add(predicted, E.scale(correction, -1)), label + ":reject-frozen-inverse-map")
    check(any(mask.bit_count() >= 4 for mask in connected), label + ":full-higher-interactions")
    if charged:
        charged_pair = insert(positions[0] + positions[1])
        removed_pair = insert(positions[0] + positions[1], include_singular=False)
        check(charged_pair.get(0) != removed_pair.get(0), label + ":saturation-in-pair-body")
    if triple:
        live, _, _, _, _, _ = pair_response(connected, n, total, (n + 2,), label + ":third-mark-live")
        direct_live = keep_marks(E.derivative(E.derivative(gamma, n), n + 1), n, (n + 2,))
        check(direct_live == live, label + ":nested-current-all-coefficients")
        triple_value = E.derivative(live, n + 2)
        check(bool(triple_value), label + ":third-collision-nonzero")
        for order in itertools.permutations(range(3)):
            differentiated = gamma
            for index in order:
                differentiated = E.derivative(differentiated, n + index)
            inversions = sum(order[i] > order[j] for i in range(3) for j in range(i + 1, 3))
            check(keep_marks(differentiated, n) == E.scale(triple_value, (-1) ** inversions),
                  label + f":three-collision-order-{order}")

    # Even gauge variation on the complete marked source and the full inverse.
    if n == 4:
        connected_gauge = quotient(zt, z, total)
        eta_dual, gamma_dual = even_gauge_inverse(connected, connected_gauge, n, total, label)
        check([p[0] for p in eta_dual] == eta, label + ":gauge-unmarked-inverse-agrees")
        response = keep_marks(E.derivative(E.derivative(gamma_dual[1], n), n + 1), n)
        check(bool(response), label + ":full-fixed-classical-gauge-response-nonzero")
        frozen = E.substitute(connected_gauge, eta + [E.basis(i) for i in range(n, total)])
        check(response == keep_marks(E.derivative(E.derivative(frozen, n), n + 1), n),
              label + ":gauge-current-collision-commutes")
        # The constant gauge response has every row and Hessian term, with its sign.
        unmarked = keep_marks(connected, n)
        gauged = keep_marks(connected_gauge, n)
        jacobian = linear_matrix(unmarked, n)
        jacobian_t = linear_matrix(gauged, n)
        first = keep_marks(E.derivative(connected, n), n)
        second = keep_marks(E.derivative(connected, n + 1), n)
        first_t = keep_marks(E.derivative(connected_gauge, n), n)
        second_t = keep_marks(E.derivative(connected_gauge, n + 1), n)
        column = lambda poly: sp.Matrix([as_sympy(E.derivative(poly, j).get(0, E.ZERO)) for j in range(n)])
        l1, l2, l1t, l2t = map(column, (first, second, first_t, second_t))
        raw_t = as_sympy(E.derivative(E.derivative(connected_gauge, n), n + 1).get(0, E.ZERO))
        inv = jacobian.inv()
        hessian_term = -(l1.T * inv * jacobian_t * inv * l2)[0]
        predicted_body = sp.simplify(raw_t + (l1t.T * inv * l2)[0]
            + (l1.T * inv * l2t)[0] + hessian_term)
        check(as_sympy(response.get(0, E.ZERO)) == predicted_body,
              label + ":all-three-gauge-exchange-terms")
    return {"coordinates": n, "block_width": b, "charged_summand": charged,
            "marks": len(positions), "source_coefficients": len(z),
            "absolute_Legendre_coefficients": len(gamma),
            "two_current_coefficients": len(pair),
            "inverse_exchange_coefficients": len(correction)}


def elementary_body():
    n, total = 2, 4
    variables = [E.basis(i) for i in range(total)]
    z = E.add(E.scalar(1), E.scale(E.multiply(E.add(variables[0], variables[2]),
                                                       E.add(variables[1], variables[3])), -1))
    connected = E.log_unit(z, total)
    _, absolute, _, _ = invert_mean(connected, n, total, "elementary-body")
    body = mark_body(connected, n)
    normalized_gamma = E.add(absolute, E.scale(body, -1))
    mixed = lambda poly: E.derivative(E.derivative(poly, n), n + 1)
    check(mixed(normalized_gamma) == E.scalar(1), "elementary-body:normalized-spurious-unit")
    check(mixed(body) == E.scalar(-1), "elementary-body:original-body-minus-unit")
    check(not mixed(absolute), "elementary-body:absolute-source-translation-zero")


def invariant_quartic():
    # Two full colour triplets with a skew pairing, no spin/chirality reduction
    # in any physical claim. These finite invariant cubic marks audit filtration.
    n, total = 6, 8
    matrix = sp.zeros(n)
    for a in range(3):
        matrix[a, a + 3], matrix[a + 3, a] = 1, -1
    full = E.full_source(matrix)
    positions = [[0, 1, 2], [3, 4, 5]]
    insert = lambda word: ordered_insertion(full, word)
    z = marked_from_insertions(n, insert, positions, "adjoint-invariant")
    connected = E.log_unit(E.scale(z, E.invq(z[0])), total)
    _, gamma, _, _ = invert_mean(connected, n, total, "adjoint-invariant")
    predicted, correction, eta, first, second, linear = pair_response(
        connected, n, total, (), "adjoint-invariant")
    actual = keep_marks(E.derivative(E.derivative(gamma, n), n + 1), n)
    check(actual == predicted, "adjoint-invariant:complete-two-mark-identity")
    check(all(not E.derivative(first, j).get(0) and not E.derivative(second, j).get(0)
              for j in range(n)), "adjoint-invariant:no-linear-mixed-rows")
    check(set(mask.bit_count() for mask in first) == {3}, "adjoint-invariant:first-mark-degree-three")
    check(set(mask.bit_count() for mask in second) == {3}, "adjoint-invariant:second-mark-degree-three")
    check(set(mask.bit_count() for mask in correction) == {4}, "adjoint-invariant:exchange-degree-four")
    check(bool(correction), "adjoint-invariant:nonzero-physical-order-correction")
    # Build the quartic formula solely from triple insertion derivatives and the
    # scalar inverse, independently of the full nonlinear identity.
    variables = [E.basis(i) for i in range(n)]
    linear_eta = E.matrix_apply(linear.inv(), variables)
    quadratic = []
    for insertion in (first, second):
        rows = []
        for j in range(n):
            value = {}
            for a in range(n):
                for b in range(n):
                    triple = E.derivative(E.derivative(E.derivative(insertion, j), a), b)
                    value = E.add(value, E.scale(E.multiply(linear_eta[a], linear_eta[b]),
                                                E.mulq(triple.get(0, E.ZERO), E.q(sp.Rational(1, 2)))))
            rows.append(value)
        quadratic.append(rows)
    explicit_quartic = E.bilinear(quadratic[0], linear.inv(), quadratic[1])
    check(correction == explicit_quartic, "adjoint-invariant:explicit-five-inverse-quartic")
    # The current-first raw four-insertion sign, and the exact Hilbert tensor bound.
    triple_squared = []
    for which, insertion in enumerate((first, second)):
        squared = sp.Integer(0)
        for j, a, b in itertools.product(range(n), repeat=3):
            derivative = E.derivative(E.derivative(E.derivative(insertion, j), a), b).get(0, E.ZERO)
            raw = E.mulq(insert(positions[which] + [j, a, b]).get(0, E.ZERO), E.invq(full[0]))
            check(derivative == raw, f"adjoint-invariant:raw-four-insertion-sign-{which}-{j}-{a}-{b}")
            squared += sp.conjugate(as_sympy(derivative)) * as_sympy(derivative)
        triple_squared.append(sp.simplify(squared))
    quartic_squared = sum(sp.factorial(4) * sp.conjugate(as_sympy(value)) * as_sympy(value)
                          for mask, value in correction.items() if mask.bit_count() == 4)
    check(quartic_squared <= 36 * triple_squared[0] * triple_squared[1],
          "adjoint-invariant:exact-six-factor-Hilbert-tensor-bound")
    # Full infinitesimal adjoint covariance of the two cubic marks.
    for color in range(3):
        generator = sp.Matrix(3, 3, lambda a, b: sp.LeviCivita(color, a, b))
        for word in positions:
            polynomial = E.scalar(1)
            for j in word:
                polynomial = E.multiply(polynomial, E.basis(j))
            derivative = {}
            for block in range(2):
                for a in range(3):
                    tangent = E.add(*(E.scale(E.basis(3 * block + b), generator[a, b]) for b in range(3)))
                    derivative = E.add(derivative, E.multiply(tangent, E.derivative(polynomial, 3 * block + a)))
            check(not derivative, f"adjoint-invariant:full-colour-generator-{color}-{word[0]}")
    return {"coordinates": n, "complete_color_triplets": 2,
            "current_mark_degrees": [3, 3], "exchange_degrees": [4],
            "third_derivative_norms_squared": [str(x) for x in triple_squared],
            "fourth_exchange_derivative_norm_squared": str(quartic_squared),
            "quartic_terms": {str(mask): E.describe(value) for mask, value in sorted(correction.items())}}


def clifford_stress():
    pauli = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)]
    zero, eye = sp.zeros(2), sp.eye(2)
    gamma = [zero.row_join(-sp.I * p).col_join((sp.I * p).row_join(zero)) for p in pauli]
    gamma.append(zero.row_join(eye).col_join(eye.row_join(zero)))
    field = sp.zeros(4)
    symbols = sp.symbols("F12 F13 F14 F23 F24 F34", real=True)
    planes = list(itertools.combinations(range(4), 2))
    curvature = sp.zeros(4)
    for (rho, sigma), value in zip(planes, symbols):
        field[rho, sigma], field[sigma, rho] = value, -value
        curvature += value * gamma[rho] * gamma[sigma]
    for nu in range(4):
        left = 2 * curvature * gamma[nu] * curvature
        right = sp.zeros(4)
        for mu in range(4):
            coefficient = sum(field[nu, rho] * field[mu, rho] for rho in range(4))
            coefficient -= sp.Rational(int(nu == mu), 4) * sum(x * x for x in field)
            right += 4 * coefficient * gamma[mu]
        for row in range(4):
            for col in range(4):
                check(sp.expand(left[row, col] - right[row, col]) == 0,
                      f"complete-six-plane-Clifford-{nu}-{row}-{col}")
    return {"independent_curvature_planes": 6, "full_spinor_entries": 64,
            "stress_coefficient_in_gQ_current": 4}


def main():
    clifford = clifford_stress()
    elementary_body()
    fixtures = [source_fixture(4, 1, False, True), source_fixture(4, 9, False),
                source_fixture(8, 1, True), source_fixture(8, 9, True)]
    invariant = invariant_quartic()
    print(json.dumps({
        "arithmetic": "exact rational complex, complete exterior polynomials",
        "input_engine_git_blob": "394152980e48d91ff013443d881c3150be2de82a",
        "Clifford": clifford, "complete_source_fixtures": fixtures,
        "adjoint_invariant_fixture": invariant,
        "assertions_passed": len(CHECKS), "assertion_labels": CHECKS,
        "scope": "Finite algebra only. No physical Haar simulation, continuum limit, uniform input-current norm or formal proof certificate."
    }, indent=2))


if __name__ == "__main__":
    main()
