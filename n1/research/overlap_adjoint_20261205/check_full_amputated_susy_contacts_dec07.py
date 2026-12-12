#!/usr/bin/env python3
"""Exact full-source checks for the Dec 7 amputated SUSY contacts.

Rational-complex exterior fixtures; no interacting lattice integral is sampled.
The imported arithmetic engine is pinned by its repository Git blob.
"""
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
ENGINE = HERE / "check_full_source_legendre_axial_dec07.py"
ENGINE_BYTES = ENGINE.read_bytes()
assert hashlib.sha1(
    b"blob " + str(len(ENGINE_BYTES)).encode() + b"\0" + ENGINE_BYTES
).hexdigest() == "394152980e48d91ff013443d881c3150be2de82a"
SPEC = importlib.util.spec_from_file_location("legendre_exact_engine", ENGINE)
E = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(E)


def check(value, label):
    if not value:
        raise AssertionError(label)
    CHECKS.append(label)


CHECKS = []


def as_sympy(value):
    return (sp.Rational(value[0].numerator, value[0].denominator)
            + sp.I * sp.Rational(value[1].numerator, value[1].denominator))


def inverse(poly, n):
    body = poly.get(0, E.ZERO)
    assert body != E.ZERO
    unit = E.scale(poly, E.invq(body))
    nilpotent = E.add(unit, E.scalar(-1))
    answer, power = E.scalar(1), E.scalar(1)
    for _ in range(n + 1):
        power = E.scale(E.multiply(power, nilpotent), -1)
        if not power:
            break
        answer = E.add(answer, power)
    return E.scale(answer, E.invq(body))


def quotient(top, bottom, n):
    return E.multiply(top, inverse(bottom, n))


def hessian(connected, n):
    return sp.Matrix(n, n, lambda i, j:
                     as_sympy(E.derivative(E.derivative(connected, int(i)), int(j))
                              .get(0, E.ZERO)))


def invert_mean(connected, n, total_variables=None):
    total_variables = total_variables or n
    variables = [E.basis(i) for i in range(total_variables)]
    means = [E.derivative(connected, i) for i in range(n)]
    linear = hessian(connected, n)
    inv_linear = linear.inv()
    tail = [E.add(means[i], E.scale(E.matrix_apply(linear, variables[:n])[i], -1))
            for i in range(n)]
    images = E.matrix_apply(inv_linear, variables[:n])
    for _ in range(total_variables + 2):
        all_images = images + variables[n:]
        residual = [E.add(variables[i], E.scale(E.substitute(tail[i], all_images), -1))
                    for i in range(n)]
        images = E.matrix_apply(inv_linear, residual)
    all_images = images + variables[n:]
    check([E.substitute(p, all_images) for p in means] == variables[:n],
          f"inverse-composition-{len(CHECKS)}")
    gamma = E.add(E.substitute(connected, all_images),
                  E.scale(E.bilinear(images, sp.eye(n), variables[:n]), -1))
    check([E.derivative(gamma, i) for i in range(n)] == images,
          f"Legendre-left-sign-{len(CHECKS)}")
    return images, gamma, means, linear


def dadd(*values):
    return (E.add(*(x[0] for x in values)), E.add(*(x[1] for x in values)))


def dscale(value, factor):
    return (E.scale(value[0], factor), E.scale(value[1], factor))


def dmultiply(left, right):
    return (E.multiply(left[0], right[0]),
            E.add(E.multiply(left[1], right[0]),
                  E.multiply(left[0], right[1])))


def dsubstitute(poly, images):
    out = ({}, {})
    for mask, coefficient in poly.items():
        word = (E.scalar(coefficient), {})
        for i, image in enumerate(images):
            if mask & (1 << i):
                word = dmultiply(word, image)
        out = dadd(out, word)
    return out


def dcompose(poly, images):
    base = dsubstitute(poly[0], images)
    explicit = E.substitute(poly[1], [x[0] for x in images])
    return (base[0], E.add(base[1], explicit))


def dmatrix_apply(matrix, vector):
    return [dadd(*(dscale(vector[j], matrix[i, j])
                   for j in range(matrix.cols))) for i in range(matrix.rows)]


def invert_even_mark(connected, marked_connected, n):
    variables = [(E.basis(i), {}) for i in range(n)]
    means = [(E.derivative(connected, i), E.derivative(marked_connected, i))
             for i in range(n)]
    linear = hessian(connected, n)
    inv_linear = linear.inv()
    lin_images = dmatrix_apply(linear, variables)
    tail = [dadd(means[i], dscale(lin_images[i], -1)) for i in range(n)]
    images = dmatrix_apply(inv_linear, variables)
    for _ in range(n + 3):
        residual = [dadd(variables[i], dscale(dcompose(tail[i], images), -1))
                    for i in range(n)]
        images = dmatrix_apply(inv_linear, residual)
    check([dcompose(p, images) for p in means] == variables,
          f"even-mark-inverse-{len(CHECKS)}")
    gamma = dcompose((connected, marked_connected), images)
    for image, variable in zip(images, variables):
        gamma = dadd(gamma, dscale(dmultiply(image, variable), -1))
    check([E.derivative(gamma[1], i) for i in range(n)]
          == [image[1] for image in images],
          f"marked-Legendre-derivative-{len(CHECKS)}")
    return images, gamma


def ordered_insertion(polynomial, positions):
    out = polynomial
    for i in positions:
        out = E.derivative(out, i)
    return E.scale(out, (-1) ** (len(positions) * (len(positions) - 1) // 2))


def fixture(chiral_dimension, b, charged):
    n = 2 * chiral_dimension
    charge = sp.diag(*([sp.Matrix([[0, 1], [-1, 0]])] * (n // 2)))
    ident = sp.eye(n)
    swap = sp.zeros(n)
    for i in range(chiral_dimension):
        swap[i, i + chiral_dimension] = 1
        swap[i + chiral_dimension, i] = 1
    fine = []
    for u, weight, gauge_value in [
            (sp.Rational(1, 2), sp.Rational(2, 5), -1),
            (sp.Rational(3, 2), sp.Rational(2, 5), 2)]:
        matrix = charge * (ident + sp.I * u * swap).inv()
        fine.append((weight, gauge_value, E.full_source(matrix)))
    if charged:
        singular = E.full_source(charge * sp.diag(*([0] * 4 + [1] * (n - 4))))
        check(singular.get(0, E.ZERO) == E.ZERO,
              f"charged-vacuum-zero-b{b}")
        check(singular.get(15) == E.ONE, f"charged-four-row-present-b{b}")
        fine.append((sp.Rational(1, 5), 3, singular))

    variables = [E.basis(i) for i in range(n)]
    dilation = [E.scale(v, sp.Rational(1, int(sp.sqrt(b)))) for v in variables]
    noise = E.exp_nilpotent(
        E.scale(E.bilinear(variables, charge.inv(), variables),
                sp.Rational(b - 1, 4 * b)), n)

    def blocked_insert(positions, gauge_derivative=False, keep_charged=True):
        out = {}
        for weight, gauge_value, polynomial in fine:
            if not keep_charged and polynomial.get(0, E.ZERO) == E.ZERO:
                continue
            inserted = ordered_insertion(polynomial, positions)
            term = E.multiply(noise, E.substitute(inserted, dilation))
            out = E.add(out, E.scale(term, weight * (gauge_value if gauge_derivative else 1)))
        return out

    z = blocked_insert([])
    zt = blocked_insert([], True)
    body = z[0]
    normalized = E.scale(z, E.invq(body))
    w = E.log_unit(normalized, n)
    wt = E.add(quotient(zt, z, n),
               E.scalar(E.negq(E.mulq(zt[0], E.invq(body)))))
    eta, gamma, means, linear = invert_mean(w, n)
    check(any(mask.bit_count() == 4 for mask in gamma),
          f"non-Gaussian-quartic-retained-n{n}-b{b}")
    eta_gauge, gamma_gauge = invert_even_mark(w, wt, n)
    check([x[0] for x in eta_gauge] == eta,
          f"gauge-inverse-value-n{n}-b{b}")
    check(gamma_gauge[1] == E.substitute(wt, eta),
          f"fixed-phi-gauge-Legendre-identity-n{n}-b{b}")
    check(any(x[1] for x in eta_gauge),
          f"nonzero-inverse-gauge-response-n{n}-b{b}")

    even_positions = [0, 1, 2, 3] if charged else [0, 1]
    ze = blocked_insert(even_positions)
    zet = blocked_insert(even_positions, True)
    insertion = quotient(ze, z, n)
    vacuum = E.mulq(ze.get(0, E.ZERO), E.invq(body))
    marked_w = E.add(insertion, E.scalar(E.negq(vacuum)))
    eta_even, gamma_even = invert_even_mark(w, marked_w, n)
    check(gamma_even[1] == E.substitute(marked_w, eta),
          f"even-mark-contact-identity-n{n}-b{b}")
    check(E.add(gamma_even[1], E.scalar(vacuum))
          == E.substitute(insertion, eta),
          f"scalar-body-contact-recovery-n{n}-b{b}")
    check(vacuum != E.ZERO, f"body-subtraction-essential-n{n}-b{b}")
    check(gamma_even[1] != E.substitute(insertion, eta),
          f"reject-discarded-vacuum-contact-n{n}-b{b}")
    if charged:
        unsaturated = blocked_insert(even_positions, keep_charged=False)
        check(ze != unsaturated, f"saturated-mark-not-discarded-b{b}")
        check(ze.get(0) != unsaturated.get(0),
              f"saturated-summand-enters-scalar-mark-b{b}")

    # Direct differentiation at fixed phi, with source-map response included.
    fixed_eta_response = E.add(
        quotient(zet, z, n),
        E.scale(E.multiply(insertion, quotient(zt, z, n)), -1))
    direct_response = dcompose((insertion, fixed_eta_response), eta_gauge)[1]
    chain_response = E.substitute(fixed_eta_response, eta)
    for j in range(n):
        chain_response = E.add(
            chain_response,
            E.multiply(eta_gauge[j][1],
                       E.substitute(E.derivative(insertion, j), eta)))
    check(direct_response == chain_response,
          f"full-fixed-phi-response-n{n}-b{b}")
    check(direct_response != E.substitute(fixed_eta_response, eta),
          f"reject-frozen-inverse-map-n{n}-b{b}")
    for i in range(n):
        implicit = E.substitute(E.derivative(wt, i), eta)
        for j in range(n):
            implicit = E.add(implicit,
                             E.multiply(E.substitute(E.derivative(means[i], j), eta),
                                        eta_gauge[j][1]))
        check(not implicit, f"implicit-gauge-response-n{n}-b{b}-row{i}")

    odd_positions = [0, 1, 2] if charged else [0]
    zo = blocked_insert(odd_positions)
    odd_insertion = quotient(zo, z, n)
    check(zo.get(0, E.ZERO) == E.ZERO,
          f"odd-vacuum-parity-n{n}-b{b}")
    kappa = E.basis(n)
    marked_full = E.add(z, E.multiply(kappa, zo))
    marked_w_odd = E.log_unit(E.scale(marked_full, E.invq(body)), n + 1)
    expected_w_odd = E.add(w, E.multiply(kappa, odd_insertion))
    check(marked_w_odd == expected_w_odd,
          f"odd-source-mark-order-n{n}-b{b}")
    marked_eta, marked_gamma, _, _ = invert_mean(marked_w_odd, n, n + 1)
    odd_gamma_derivative = E.derivative(marked_gamma, n)
    check(odd_gamma_derivative == E.substitute(odd_insertion, eta),
          f"odd-mark-Legendre-contact-n{n}-b{b}")
    check(any(mask & (1 << n) for p in marked_eta for mask in p),
          f"nilpotent-mean-shift-retained-n{n}-b{b}")
    check(odd_gamma_derivative
          != E.substitute(odd_insertion, E.matrix_apply(linear.inv(), variables)),
          f"reject-only-linear-amputation-n{n}-b{b}")
    original_row = [as_sympy(E.derivative(odd_insertion, i).get(0, E.ZERO))
                    for i in range(n)]
    amputated_row = [as_sympy(E.derivative(odd_gamma_derivative, i).get(0, E.ZERO))
                     for i in range(n)]
    original_norm = sp.simplify(sum(sp.conjugate(x) * x for x in original_row))
    amputated_norm = sp.simplify(sum(sp.conjugate(x) * x for x in amputated_row))
    bound = sp.Rational(2 * b, b + 1) ** 2 * original_norm
    check(sp.simplify(bound - amputated_norm) >= 0,
          f"one-leg-exact-norm-bound-n{n}-b{b}")
    return {
        "coordinates": n, "block_width": b, "charged_summand": charged,
        "source_coefficients": len(z), "legendre_coefficients": len(gamma),
        "even_mark_coefficients": len(gamma_even[1]),
        "odd_mark_coefficients": len(odd_gamma_derivative),
        "one_leg_input_norm_squared": str(original_norm),
        "one_leg_amputated_norm_squared": str(amputated_norm),
        "source_scalar_contact": E.describe(vacuum),
    }


def exact_local_contact():
    """Direct odd product differentiation versus full local spinor contact."""
    pauli = [sp.Matrix([[0, 1], [1, 0]]),
             sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)]
    zero, eye = sp.zeros(2), sp.eye(2)
    gamma = [zero.row_join(-sp.I * p).col_join((sp.I * p).row_join(zero))
             for p in pauli]
    gamma.append(zero.row_join(eye).col_join(eye.row_join(zero)))
    charge = gamma[1] * gamma[3]
    check(charge.T == -charge, "full-Clifford-skew-charge")
    check(charge.H * charge == sp.eye(4), "full-Clifford-unitary-charge")
    for mu in range(4):
        check(gamma[mu].T * charge == -charge * gamma[mu],
              f"full-Clifford-transpose-{mu}")
    planes = [gamma[r] * gamma[s] for r in range(4) for s in range(r + 1, 4)]
    field = [[sum((sp.Rational((site + 1) * (a + 2) + p, 7 + p) * plane
                   for p, plane in enumerate(planes)), sp.zeros(4))
              for a in range(3)] for site in range(2)]
    for site in range(2):
        for a in range(3):
            check(field[site][a].T * charge == -charge * field[site][a],
                  f"all-six-curvature-planes-{site}-{a}")

    generators = [-sp.I * p / 2 for p in pauli]
    link = sp.Rational(3, 5) * eye + sp.I * sp.Rational(4, 5) * pauli[2]
    rest = sp.Rational(5, 13) * eye + sp.I * sp.Rational(12, 13) * pauli[0]
    adjoint = sp.Matrix(3, 3, lambda a, b:
                        sp.simplify(-2 * sp.trace(
                            generators[a] * link * generators[b] * link.H)))
    dadjoint = [sp.Matrix(3, 3, lambda a, b:
                         sp.simplify(-2 * sp.trace(
                             generators[a] * (generators[c] * link * generators[b] * link.H
                                              - link * generators[b] * link.H * generators[c]))))
                for c in range(3)]
    h = sp.trace(link * rest) / 2
    dh = [sp.simplify(sp.trace(t * link * rest) / 2) for t in generators]
    check(adjoint.T * adjoint == sp.eye(3), "actual-SU2-adjoint-orthogonal")
    variables = [E.basis(i) for i in range(24)]
    rows, drows = [], []
    for s in range(5):
        row = [sp.Integer(0)] * 24
        derivative_rows = [[sp.Integer(0)] * 24 for _ in range(3)]
        row[4 * (s % 3) + s % 4] = sp.Rational(s + 1, 7)
        for a in range(3):
            row[12 + 4 * a + (s + 1) % 4] += adjoint[s % 3, a]
            for c in range(3):
                derivative_rows[c][12 + 4 * a + (s + 1) % 4] = dadjoint[c][s % 3, a]
        rows.append(row)
        drows.append(derivative_rows)

    def row_poly(row):
        return E.add(*(E.scale(v, coefficient) for v, coefficient in zip(variables, row)))

    row_values = [row_poly(row) for row in rows]
    def product(items):
        answer = E.scalar(1)
        for item in items:
            answer = E.multiply(answer, item)
        return answer

    g, direction = sp.Rational(2), 1
    tested = 0
    for site in range(2):
        for spin in range(4):
            xi = sp.eye(4)[:, spin]
            shift = [sp.Integer(0)] * 24
            for a in range(3):
                for j in range(4):
                    shift[12 * site + 4 * a + j] = (2 / g) * (field[site][a] * xi)[j]
            tangent = []
            for a in range(3):
                value = {}
                for color in range(3):
                    for j in range(4):
                        color_coefficient = (int(a == color) if site == 0
                                             else adjoint[a, color])
                        value = E.add(value, E.scale(
                            variables[12 * site + 4 * color + j],
                            (g / 2) * color_coefficient * (charge * gamma[direction] * xi)[j]))
                tangent.append(value)
            for positions in [[], [0], [0, 1], [2, 0, 3], [0, 1, 2, 3], [1, 1, 4]]:
                factors = [row_values[s] for s in positions]
                word = product(factors)
                observable = E.scale(word, h)
                direct = E.multiply(E.add(*(E.scale(tangent[a], dh[a])
                                           for a in range(3))), word)
                for k, s in enumerate(positions):
                    qrow = E.scalar(sum(rows[s][j] * shift[j] for j in range(24)))
                    for a in range(3):
                        qrow = E.add(qrow, E.multiply(tangent[a], row_poly(drows[s][a])))
                    direct = E.add(direct, E.scale(
                        product(factors[:k] + [qrow] + factors[k + 1:]),
                        h * (-1) ** k))
                dx_observable = []
                for a in range(3):
                    value = E.scale(word, dh[a])
                    for k, s in enumerate(positions):
                        value = E.add(value, E.scale(
                            product(factors[:k] + [row_poly(drows[s][a])] + factors[k + 1:]), h))
                    dx_observable.append(value)
                contact_spinor = [{} for _ in range(4)]
                for out in range(4):
                    for a in range(3):
                        endpoint_derivative = (dx_observable[a] if site == 0 else
                            E.add(*(E.scale(dx_observable[c], adjoint[c, a]) for c in range(3))))
                        for j in range(4):
                            contact_spinor[out] = E.add(
                                contact_spinor[out],
                                E.scale(E.multiply(variables[12 * site + 4 * a + j],
                                                   endpoint_derivative),
                                        g * g * gamma[direction][out, j] / 2))
                            coefficient = -2 * (field[site][a] * charge.inv())[out, j]
                            contact_spinor[out] = E.add(
                                contact_spinor[out],
                                E.scale(E.derivative(observable, 12 * site + 4 * a + j),
                                        coefficient))
                contracted = E.add(*(E.scale(contact_spinor[out], (xi.T * charge)[out])
                                     for out in range(4)))
                check(E.scale(direct, g) == contracted,
                      f"actual-endpoint-contact-{site}-{spin}-{positions}")
                tested += 1
    return {"full_spinor_components": 4, "colors": 3, "endpoints": 2,
            "complete_finite_words": tested, "field_coordinates": 24}


def main():
    local = exact_local_contact()
    fixtures = [fixture(2, 1, False), fixture(2, 9, False),
                fixture(4, 1, True), fixture(4, 9, True)]
    print(json.dumps({
        "arithmetic": "exact rational complex",
        "local_contacts": local,
        "fixtures": fixtures,
        "assertions_passed": len(CHECKS),
        "assertion_labels": CHECKS,
        "scope": ("Full finite source, contact and Legendre identities. "
                  "No physical Haar simulation, continuum convergence, "
                  "uniform higher-contact bound or formal proof certification.")
    }, indent=2))


if __name__ == "__main__":
    main()
