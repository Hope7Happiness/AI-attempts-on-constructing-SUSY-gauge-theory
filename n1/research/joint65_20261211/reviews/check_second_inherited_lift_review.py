#!/usr/bin/env python3
"""Independent exact exterior-algebra review of the complete second lift.

Reviewer: ChatGPT GPT-6 Astra Pro /root/scope_audit, under Li Botao.
The four-variable skew fixture tests signs and the untranslated remainder
identity. It is not a physical lattice simulation or a volume estimate.
Only Python's standard library is used.
"""
from fractions import Fraction as F
import json

# Exact coefficients a + b sqrt(3), with a,b rational.
ZERO = (F(0), F(0))
ONE = (F(1), F(0))
ROOT3 = (F(0), F(1))


def scalar(a):
    return (F(a), F(0))


def addc(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mulc(a, b):
    return (a[0] * b[0] + 3 * a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def padd(a, b):
    out = dict(a)
    for m, c in b.items():
        out[m] = addc(out.get(m, ZERO), c)
        if out[m] == ZERO:
            del out[m]
    return out


def scale(a, c):
    return {m: mulc(v, c) for m, v in a.items()
            if mulc(v, c) != ZERO}


def pmul(a, b):
    out = {}
    for m, c in a.items():
        for n, d in b.items():
            if m & n:
                continue
            inversions = sum((n & ((1 << i) - 1)).bit_count()
                             for i in range(8) if (m >> i) & 1)
            value = mulc(mulc(c, d), scalar((-1) ** inversions))
            out[m | n] = addc(out.get(m | n, ZERO), value)
    return {m: c for m, c in out.items() if c != ZERO}


def pexp(a):
    assert 0 not in a
    out = term = {0: ONE}
    for j in range(1, 9):
        term = scale(pmul(term, a), scalar(F(1, j)))
        if not term:
            break
        out = padd(out, term)
    return out


def integrate(a):
    # Ordered orientation: integral chi_0 chi_1 chi_2 chi_3 = 1.
    return {m ^ 15: c for m, c in a.items() if m & 15 == 15}


def subpoly(a, images):
    out = {}
    for m, c in a.items():
        term = {0: c}
        for j in range(8):
            if (m >> j) & 1:
                term = pmul(term, images[j])
        out = padd(out, term)
    return out


def transpose(a):
    return list(map(list, zip(*a)))


def mmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def mscale(a, c):
    return [[c * x for x in row] for row in a]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    aug = [list(row) + ident for row, ident in zip(a, eye(n))]
    for j in range(n):
        k = next(k for k in range(j, n) if aug[k][j])
        aug[j], aug[k] = aug[k], aug[j]
        pivot = aug[j][j]
        aug[j] = [x / pivot for x in aug[j]]
        for k in range(n):
            if k != j:
                factor = aug[k][j]
                aug[k] = [x - factor * y for x, y in zip(aug[k], aug[j])]
    return [row[n:] for row in aug]


def bilinear(left, matrix, right, coefficient):
    out = {}
    for i in range(len(left)):
        for j in range(len(right)):
            out = padd(out, scale(pmul(left[i], right[j]),
                                  mulc(coefficient, scalar(matrix[i][j]))))
    return out


def linear(matrix, fields, coefficient=ONE):
    return [bilinear([{0: ONE}], [row], fields, coefficient)
            for row in matrix]


def run():
    checks = 0

    def check(statement):
        nonlocal checks
        assert statement
        checks += 1

    def equal_polynomials(a, b):
        for m in range(256):
            check(a.get(m, ZERO) == b.get(m, ZERO))

    fields = [{1 << i: ONE} for i in range(8)]
    fine, coarse, source = fields[:4], fields[4:6], fields[6:]
    charge = [[F(0), F(1), F(0), F(0)],
              [F(-1), F(0), F(0), F(0)],
              [F(0), F(0), F(0), F(1)],
              [F(0), F(0), F(-1), F(0)]]
    coarse_charge = [[F(0), F(1)], [F(-1), F(0)]]
    skew = [[F(0), F(2), F(1, 7), F(1, 11)],
            [F(-2), F(0), F(1, 13), F(-1, 17)],
            [F(-1, 7), F(-1, 13), F(0), F(3)],
            [F(-1, 11), F(1, 17), F(-3), F(0)]]
    average = [[F(3, 5), F(0), F(4, 5), F(0)],
               [F(0), F(3, 5), F(0), F(4, 5)]]
    mixed = [[F(2, 3), F(-1, 5), F(3, 7), F(1, 11)],
             [F(-1, 2), F(1, 3), F(2, 7), F(-3, 11)]]
    contact = [[F(0), F(2, 13)], [F(-2, 13), F(0)]]
    charge_inverse = inverse(charge)
    original_dirac = mmul(charge_inverse, skew)
    lifted = madd(original_dirac, mmul(transpose(average), average))
    lifted_inverse = inverse(lifted)
    lifted_skew = mmul(charge, lifted)
    check(mmul(average, transpose(average)) == eye(2))
    check(mmul(charge, transpose(average)) ==
          mmul(transpose(average), coarse_charge))
    check(transpose(lifted_skew) == mscale(lifted_skew, F(-1)))
    check(mmul(original_dirac, transpose(original_dirac)) !=
          mmul(transpose(original_dirac), original_dirac))
    pfaffian = (lifted_skew[0][1] * lifted_skew[2][3]
                - lifted_skew[0][2] * lifted_skew[1][3]
                + lifted_skew[0][3] * lifted_skew[1][2])
    new_dirac = mscale(madd(eye(2), mscale(
        mmul(mmul(average, lifted_inverse), transpose(average)), F(-1))), F(3))
    new_mixed = mmul(mmul(mixed, lifted_inverse), transpose(average))
    new_contact = madd(contact, mmul(mmul(mmul(
        mixed, lifted_inverse), charge_inverse), transpose(mixed)))
    interaction = {15: scalar(F(1, 7)),
                   (1 << 6) | (1 << 7) | (1 << 0) | (1 << 3): scalar(F(1, 11)),
                   15 | (1 << 6) | (1 << 7): scalar(F(-1, 17))}
    spectators = [{0: ONE}, fine[0],
                  padd(fine[1], scale(pmul(pmul(fine[0], fine[2]), fine[3]),
                                     scalar(F(1, 19))))]
    for sign in (-1, 1):
        gaussian = bilinear(fine, lifted_skew, fine, scalar(F(sign, 2)))
        check(integrate(pexp(gaussian)) == {0: scalar(pfaffian)})
        original = padd(gaussian,
                        bilinear(coarse, coarse_charge, coarse, scalar(F(3 * sign, 2))))
        original = padd(original, bilinear(coarse,
                        mmul(coarse_charge, average), fine, mulc(scalar(-sign), ROOT3)))
        original = padd(original, bilinear(source, mixed, fine, ONE))
        original = padd(original, bilinear(source, contact, source, scalar(F(sign, 2))))
        output = bilinear(coarse, mmul(coarse_charge, new_dirac),
                          coarse, scalar(F(sign, 2)))
        output = padd(output, bilinear(source, new_mixed, coarse, ROOT3))
        output = padd(output, bilinear(source, new_contact, source, scalar(F(sign, 2))))
        mean = linear(mmul(lifted_inverse, transpose(average)), coarse, ROOT3)
        source_mean = linear(mmul(mmul(lifted_inverse, charge_inverse),
                                  transpose(mixed)), source, scalar(sign))
        translated = [padd(padd(fine[i], mean[i]), source_mean[i]) for i in range(4)]
        images = translated + fields[4:]
        for remainder in ({}, interaction):
            for spectator in spectators:
                direct = scale(integrate(pmul(pexp(padd(original, remainder)), spectator)),
                               scalar(F(1, 3)))
                translated_integrand = subpoly(pmul(pexp(remainder), spectator), images)
                normalized_integral = scale(integrate(
                    pmul(pexp(gaussian), translated_integrand)), scalar(1 / pfaffian))
                result = scale(pmul(pexp(output), normalized_integral),
                               scalar(pfaffian / 3))
                equal_polynomials(direct, result)
        for i in range(4):
            for j in range(4):
                moment = scale(integrate(pmul(pexp(gaussian), pmul(fine[i], fine[j]))),
                               scalar(1 / pfaffian))
                check(moment == ({0: scalar(-sign * mmul(
                    lifted_inverse, charge_inverse)[i][j])}
                                 if mmul(lifted_inverse, charge_inverse)[i][j] else {}))

    path_constant = 2 * 32 * 9 ** 4
    check(path_constant == 419904)
    check(F(1) - F(1, path_constant) >= F(1, 2))
    check(F(1) - F(3, path_constant) >= F(1, 2))
    check(F(2 * path_constant, 3) >= max(F(2), F(4)))
    check(F(56 * path_constant, 3) >= max(F(10, 3), F(8)))
    check(F(3, 4 * path_constant) == F(1, 559872))
    check(F(3, 112 * path_constant) == F(1, 15676416))
    check(F(1, 2 * path_constant) >= F(1, 12 * 36 ** 4))
    check(F(42, 84 * path_constant) == F(1, 2 * path_constant))
    return {"checks": checks, "coefficient_field": "Q(sqrt(3))",
            "gaussian_signs": [-1, 1], "all_polynomial_coefficients_checked": 256,
            "full_integral_comparisons": 12,
            "interaction_degrees": [4, 6],
            "spectator_parities": ["even", "odd"],
            "nonnormal_charge_compatible_fixture": True,
            "scope": "Exact finite Berezin identities and rational constants only; "
                     "not physical gauge integration, cutoff uniformity or proof certification."}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
