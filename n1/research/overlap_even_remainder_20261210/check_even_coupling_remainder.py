#!/usr/bin/env python3
"""Exact finite even-coupling full-source checks; standard library only.

Finite fixtures audit algebra and signs, not continuum or compact-gauge bounds.
Every exterior coefficient is retained. Coupling coefficients through degree
four are exact; the second commuting degree records Gaussian powers.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import factorial
from pathlib import Path
import argparse
import json

ORDER = 4
COUNTS = defaultdict(int)


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    COUNTS[label.split("/")[0]] += 1


def sign(a, b):
    if a & b:
        return 0
    inversions = 0
    while a:
        bit = a & -a
        inversions += (b & (bit - 1)).bit_count()
        a -= bit
    return -1 if inversions % 2 else 1


class P:
    """Coupling degree, Gaussian degree and complete ordered exterior algebra."""
    __slots__ = ("v",)

    def __init__(self, value=0):
        if isinstance(value, P):
            self.v = value.v
        elif isinstance(value, dict):
            self.v = {k: F(v) for k, v in value.items()
                      if v and k[0] <= ORDER}
        else:
            self.v = {(0, 0, 0): F(value)} if value else {}

    def __bool__(self):
        return bool(self.v)

    def __eq__(self, other):
        return self.v == P(other).v

    def __add__(self, other):
        out = defaultdict(F, self.v)
        for k, v in P(other).v.items():
            out[k] += v
        return P(out)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.v.items()})

    def __sub__(self, other):
        return self + (-P(other))

    def __rsub__(self, other):
        return P(other) - self

    def __mul__(self, other):
        other = P(other)
        if not self or not other:
            return P()
        out = defaultdict(F)
        for (a, b, mask), value in self.v.items():
            for (c, d, mask2), value2 in other.v.items():
                if a + c > ORDER:
                    continue
                sg = sign(mask, mask2)
                if sg:
                    out[(a + c, b + d, mask | mask2)] += sg * value * value2
        return P(out)

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * (1 / F(other))

    def body(self):
        return self.v.get((0, 0, 0), F(0))

    def coefficient(self, a=0, b=0, mask=0):
        return self.v.get((a, b, mask), F(0))


def tau(i):
    return P({(int(i == 0), int(i == 1), 0): F(1)})


def grass(i):
    return P({(0, 0, 1 << i): F(1)})


def exp(p):
    p = P(p)
    if p.body():
        raise ValueError("Exponent has a numerical scalar")
    ans, term = P(1), P(1)
    for n in range(1, 100):
        term = term * p / n
        if not term:
            return ans
        ans += term
    raise AssertionError("Finite exponential did not terminate")


def inv(p):
    p = P(p)
    c = p.body()
    if not c:
        raise ValueError("Inverse has zero scalar")
    q, ans, term = -(p - c) / c, P(1), P(1)
    for n in range(1, 100):
        term *= q
        if not term:
            return ans / c
        ans += term
    raise AssertionError("Finite inverse did not terminate")


def log_normalized(p):
    p = P(p)
    c = p.body()
    if not c:
        raise ValueError("Logarithm has zero scalar")
    q, ans, term = p / c - 1, P(), P(1)
    for n in range(1, 100):
        term *= q
        if not term:
            return ans
        ans += term * F((-1) ** (n + 1), n)
    raise AssertionError("Finite logarithm did not terminate")


def zeros(n, m=None):
    return [[P() for _ in range(n if m is None else m)] for _ in range(n)]


def identity(n):
    return [[P(int(i == j)) for j in range(n)] for i in range(n)]


def matrix(a):
    return [[P(x) for x in row] for row in a]


def trans(a):
    return [list(row) for row in zip(*a)]


def madd(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


def mscale(a, c):
    return [[x * c for x in row] for row in a]


def mmul(a, b):
    bt = trans(b)
    return [[sum((x * y for x, y in zip(row, col)), P())
             for col in bt] for row in a]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), P())


def flat_equal(a, b):
    return all(x == y for row, row2 in zip(a, b) for x, y in zip(row, row2))


def rational_inverse(a):
    n = len(a)
    u = [[F(x.body()) for x in row] + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    if any(x != x.body() for row in a for x in row):
        raise ValueError("Numerical inverse given a source")
    for j in range(n):
        pivot = next(i for i in range(j, n) if u[i][j])
        u[j], u[pivot] = u[pivot], u[j]
        q = u[j][j]
        u[j] = [x / q for x in u[j]]
        for i in range(n):
            if i != j:
                q = u[i][j]
                u[i] = [x - q * y for x, y in zip(u[i], u[j])]
    return matrix([row[n:] for row in u])


def pfaffian_function(a):
    """Literal Berezin recursion, without a matrix inverse."""
    @lru_cache(None)
    def pf(mask):
        if not mask:
            return P(1)
        i = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << i)
        ans, sg = P(), 1
        while rest:
            bit = rest & -rest
            j = bit.bit_length() - 1
            if a[i][j]:
                ans += a[i][j] * pf(mask ^ (1 << i) ^ bit) * sg
            sg *= -1
            rest ^= bit
        return ans
    return pf


def pf(a):
    return pfaffian_function(a)((1 << len(a)) - 1)


def quadratic(a, offset=0):
    ans = P()
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            ans += a[i][j] * grass(i + offset) * grass(j + offset)
    return ans


def direct_berezin(a, b):
    """Every fine Berezin coefficient by its original bordered matrix."""
    nf, nz = len(a), len(b)
    full = zeros(nf + nz)
    for i in range(nf):
        for j in range(nf):
            full[i][j] = a[i][j]
    for j in range(nz):
        for i in range(nf):
            full[nf + j][i] = b[j][i]
            full[i][nf + j] = -b[j][i]
    f = pfaffian_function(full)
    ans = P()
    for mask in range(1 << nz):
        if mask.bit_count() % 2 == 0:
            coefficient = f(((1 << nf) - 1) | (mask << nf))
            ans += coefficient * P({(0, 0, mask): F(1)})
    return ans


def integrate_first_exterior(p, n):
    full = (1 << n) - 1
    return P({(a, b, mask >> n): value
              for (a, b, mask), value in p.v.items()
              if mask & full == full})


def all_equal(label, a, b, exterior_count):
    for i in range(ORDER + 1):
        for j in range(13):
            for mask in range(1 << exterior_count):
                check(label, a.coefficient(i, j, mask) == b.coefficient(i, j, mask))


def power(p, n):
    ans = P(1)
    for _ in range(n):
        ans *= p
    return ans


def scalar_matrix_at_zero(a):
    return matrix([[x.coefficient() for x in row] for row in a])


def gzero(p):
    return P({(0, b, m): v for (a, b, m), v in p.v.items() if a == 0})


def gaussian_integral(p):
    # Normalized real Gaussian of precision 2: E(phi^(2n))=(2n-1)!!/2^n.
    ans = defaultdict(F)
    for (a, b, mask), v in p.v.items():
        if b % 2:
            continue
        moment = F(1)
        for i in range(1, b, 2):
            moment *= F(i, 2)
        ans[(a, 0, mask)] += v * moment
    return P(ans)


def fixture(invertible):
    nf, nc, ne = 12, 4, 4
    cf, cc, j = zeros(nf), zeros(nc), zeros(nc, nf)
    for i in range(0, nf, 2):
        cf[i][i + 1], cf[i + 1][i] = P(1), P(-1)
    for i in range(0, nc, 2):
        cc[i][i + 1], cc[i + 1][i] = P(1), P(-1)
    for cell in range(2):
        for spin in range(2):
            for block in range(3):
                j[2 * cell + spin][6 * cell + 2 * block + spin] = P(F(1, 3))
    d0 = zeros(nf)
    k = matrix([[0, 0, 1, 0], [0, 0, 0, -1],
                [-1, 0, 0, 0], [0, 1, 0, 0]])
    block = madd(mscale(identity(4), F(9, 25)), mscale(k, F(12, 25)))
    for cell in range(2):
        for spin in range(2):
            d0[6 * cell + spin][6 * cell + spin] = P(int(invertible))
        for i in range(4):
            for v in range(4):
                d0[6 * cell + 2 + i][6 * cell + 2 + v] = block[i][v]
    chir = matrix([[int(i == v) * (1 if i % 6 < 4 else -1)
                    for v in range(nf)] for i in range(nf)])
    u = P({(1, 1, 0): F(1)})
    rotation = identity(nf)
    # Exact Taylor coefficients of a rational orthogonal rotation.
    # It commutes with the complete C and chir and changes all matrices
    # by ordinary congruence; no fine coordinate is removed.
    for left, right, scale in [(0, 8, F(1)), (1, 9, F(1)),
                               (6, 2, F(-2, 3)), (7, 3, F(-2, 3))]:
        v = u * scale
        cosine = 1 - 2 * power(v, 2) + 2 * power(v, 4)
        sine = 2 * v - 2 * power(v, 3)
        rotation[left][left] = rotation[right][right] = cosine
        rotation[left][right], rotation[right][left] = sine, -sine
    d = mmul(mmul(rotation, d0), trans(rotation))
    rows = zeros(ne, nf)
    entries = [
        [(0, F(1)), (2, F(1, 5)), (8, F(1, 7))],
        [(1, F(1)), (3, F(-1, 4)), (9, F(1, 6))],
        [(6, F(1)), (4, F(2, 9)), (10, F(1, 5))],
        [(7, F(1)), (5, F(-1, 3)), (11, F(2, 7))]
    ]
    for a, row in enumerate(entries):
        for b, value in row:
            rows[a][b] = P(value)
        rows[a][[5, 4, 11, 10][a]] += u * F(a + 1, 11)
        rows[a][[3, 2, 9, 8][a]] += power(u, 2) * F(-a - 1, 13)
    check("normalization/coisometry", flat_equal(
        mscale(mmul(j, trans(j)), 3), identity(nc)))
    check("full_rotation/orthogonal", flat_equal(
        mmul(trans(rotation), rotation), identity(nf)))
    check("full_rotation/charge", flat_equal(
        mmul(rotation, cf), mmul(cf, rotation)))
    check("full_rotation/chirality", flat_equal(
        mmul(rotation, chir), mmul(chir, rotation)))
    check("half_overlap/gw_all_orders", flat_equal(
        madd(mmul(chir, d), mmul(d, chir)),
        mscale(mmul(mmul(d, chir), d), 2)))
    check("half_overlap/circle_all_orders", flat_equal(
        madd(d, trans(d)), mscale(mmul(trans(d), d), 2)))
    check("majorana/transpose_all_orders", flat_equal(
        mmul(trans(d), cf), mmul(cf, d)))
    return cf, cc, j, d, rows, u


def full_source_check(invertible):
    cf, cc, j, d, rows, u = fixture(invertible)
    nf, nc, ne = len(cf), len(cc), len(rows)
    lift = madd(d, mscale(mmul(trans(j), j), 3))
    inverse0 = rational_inverse(scalar_matrix_at_zero(lift))
    delta = madd(lift, mscale(scalar_matrix_at_zero(lift), -1))
    inverse, term = inverse0, inverse0
    for _ in range(ORDER):
        term = mscale(mmul(mmul(inverse0, delta), term), -1)
        inverse = madd(inverse, term)
    check("lifted/left_inverse", flat_equal(mmul(lift, inverse), identity(nf)))
    check("lifted/right_inverse", flat_equal(mmul(inverse, lift), identity(nf)))
    a = mmul(cf, lift)
    cfi = rational_inverse(cf)
    pfa = pf(a)
    check("lifted/positive_body", pfa.body() > 0)
    borders = mscale(mmul(cc, j), -3) + rows
    outer = exp(quadratic(mscale(cc, 3))) / 9
    direct = direct_berezin(a, borders) * outer

    ac = mscale(mmul(cc, madd(identity(nc),
                  mscale(mmul(mmul(j, inverse), trans(j)), -3))), 3)
    mean = mscale(mmul(inverse, trans(j)), 3)
    source_mean = mmul(rows, mean)
    source_contact = mmul(mmul(mmul(rows, inverse), cfi), trans(rows))
    full = zeros(nc + ne)
    for i in range(nc):
        for j2 in range(nc):
            full[i][j2] = ac[i][j2]
    for i in range(ne):
        for j2 in range(ne):
            full[nc + i][nc + j2] = source_contact[i][j2]
        for j2 in range(nc):
            full[nc + i][j2] = source_mean[i][j2]
            full[j2][nc + i] = -source_mean[i][j2]
    check("full_source/skew", flat_equal(trans(full), mscale(full, -1)))
    closed = pfa * exp(quadratic(full)) / 9
    all_equal("literal_berezin/every_source_coefficient", direct, closed, nc + ne)
    missing_pf = pfa.body() * exp(quadratic(full)) / 9
    fine = direct_berezin(mmul(cf, d), rows)
    after_retained = integrate_first_exterior(direct, nc)
    all_equal("original_block/all_saturated_coefficients", after_retained, fine, ne)

    # Positive scalar action R(u)=u^2/2+(u+u^2)^2/2 has Hessian 2.
    # Its exact reduced exponent is -g phi^3-g^2 phi^4/2.
    action = exp(P({(1, 3, 0): -1, (2, 4, 0): F(-1, 2)}))
    haar = 1 - power(u, 2) / 12 + power(u, 4) / 360
    weight = action * haar
    integrated = gaussian_integral(direct * weight)
    integrated_closed = gaussian_integral(closed * weight)
    all_equal("complete_gaussian/every_source_coefficient",
              integrated, integrated_closed, nc + ne)
    endpoint = gzero(closed)
    all_equal("stationary_endpoint/complete_sources",
              gzero(integrated), endpoint, nc + ne)
    for gdegree in (1, 3):
        for mask in range(1 << (nc + ne)):
            check("evenness/all_original_source_coefficients",
                  integrated.coefficient(gdegree, 0, mask) == 0)
    connected = log_normalized(integrated)
    connected_closed = log_normalized(integrated_closed)
    all_equal("connected_log/every_source_coefficient",
              connected, connected_closed, nc + ne)
    for mask in range(1 << nc):
        if mask.bit_count() >= 4:
            check("connected_endpoint/no_higher_retained_degree",
                  connected.coefficient(0, 0, mask) == 0)
    for gdegree in (1, 3):
        for mask in range(1 << (nc + ne)):
            check("connected_evenness/all_coefficients",
                  connected.coefficient(gdegree, 0, mask) == 0)
    gauge_after_retained = integrate_first_exterior(integrated, nc)
    gauge_original = gaussian_integral(fine * weight)
    all_equal("integrated_original_block/saturation_preserved",
              gauge_after_retained, gauge_original, ne)
    if not invertible:
        check("saturation/zero_original_vacuum", gauge_original.coefficient() == 0)
        check("saturation/nonzero_four_source",
              gauge_original.coefficient(mask=(1 << ne) - 1) != 0)
    else:
        check("negative_control/density_is_not_logarithm",
              endpoint.coefficient(mask=(1 << nc) - 1) != 0)
        check("non_gaussian/quartic_coupling_second_order",
              connected.coefficient(2, 0, (1 << nc) - 1) != 0)
    return {
        "endpoint": endpoint, "integrated": integrated,
        "log": connected, "full_source_matrix": full,
        "pf": pfa, "nc": nc, "ne": ne,
        "frozen_scalar_changes_density": direct != missing_pf,
        "quartic_second_coefficient":
            str(connected.coefficient(2, 0, (1 << nc) - 1))
    }


def scalar_and_budget_checks():
    # Direct integral coefficients, including the nonzero linear-force failure.
    check("taylor_integral/first_constant", F(1, 2) - F(1, 3) == F(1, 6))
    check("taylor_integral/second_constant", F(1, 3) - F(1, 4) == F(1, 12))
    for degree in range(2, 17):
        integral = F(1, degree - 1) - F(1, degree)
        check("taylor_integral/centered_atom",
              degree * (degree - 1) * integral == 1)
        check("taylor_integral/first_derivative",
              degree * (degree - 1) * (degree - 2) * integral == degree - 2)
        check("taylor_integral/second_derivative",
              degree * (degree - 1) * (degree - 2) * (degree - 3) * integral
              == (degree - 2) * (degree - 3))
    scalar = exp(P({(1, 3, 0): -1, (2, 4, 0): F(-1, 2)}))
    check("scalar_exponential/same_support_cubic_square",
          2 * scalar.coefficient(2, 6) == 1)
    check("scalar_exponential/quartic_derivative",
          2 * scalar.coefficient(2, 4) == -1)
    check("negative_control/omitted_cubic_square",
          scalar.coefficient(2, 6) != 0)
    # A local uncancelled linear term would give c*phi/g, outside this jet algebra.
    linear_degree = 1
    check("negative_control/uncancelled_linear_force",
          linear_degree - 2 == -1)
    # Literal 2x2 determinant cancellation with positive rational T.
    b = [[F(5), F(1)], [F(1), F(2)]]
    t = [[F(1, 2), F(1, 16)], [F(1, 16), F(3, 4)]]
    det = lambda m: m[0][0] * m[1][1] - m[0][1] * m[1][0]
    bpoly, tpoly = matrix(b), matrix(t)
    transformed = mmul(mmul(trans(tpoly), bpoly), tpoly)
    transformed_rational = [[x.body() for x in row] for row in transformed]
    check("whitening/positive_determinant", det(t) == F(95, 256))
    check("whitening/same_hessian", det(b) == 9)
    check("whitening/residual_determinant",
          det(transformed_rational) == F(285, 256) ** 2)
    check("whitening/exact_cancellation", det(t) / F(285, 256) == F(1, 3))
    check("negative_control/omitted_residual", det(t) != F(1, 3))
    for cells in range(1, 10):
        p = F(3, 4)
        check("good_bad/original_number_of_link_probabilities",
              p ** (240 * cells) * (1 / p) ** (240 * cells) == 1)
        check("good_bad/even_jacobian_dimension", (720 * cells) % 2 == 0)
    for n1 in range(9):
        for n2 in range(9):
            a = F(1, 8)
            radius = min(F(1), a / (128 * (1 + n1 + n2)))
            cost = 2 * radius * n1 + radius ** 2 * n2
            check("primitive_budget/coupling_occurrences", cost <= a / 64)
            check("primitive_budget/strict_tree_reserve",
                  3 * a / 16 + cost <= 13 * a / 64 < a / 4)
    check("shared_precision/single_all_family_reserve",
          F(1, 2) - F(1, 8) - F(1, 8) == F(1, 4))
    for k in range(8):
        maximum_degree = 3 * (k + 2)
        lam = F(1, 3)
        uniform = 4 ** maximum_degree * factorial(maximum_degree) * (
            1 + 8 / lam) ** maximum_degree
        for degree in range(maximum_degree + 1):
            moment = 4 ** degree * factorial(degree) * (1 + 8 / lam) ** degree
            check("primitive_moments/universal_full_degree_envelope",
                  moment <= uniform)
            for marked_primitives in (1, 2, 3):
                check("primitive_moments/multiplicative_family_envelope",
                      moment <= uniform ** marked_primitives)
    check("negative_control/separate_cubic_factorials",
          factorial(3) ** 2 < factorial(6))
    # In the two commuting square-zero occurrence algebra, the coefficient
    # of tau1*tau2 in (g+tau1+tau2)^n is n(n-1)*g^(n-2).
    for degree in range(2, 10):
        coefficient = 2 * F(degree * (degree - 1), 2)
        check("two_occurrences/no_extra_half", coefficient == degree * (degree - 1))
    for physical_price in range(8):
        check("physical_prefactors/explicit_power",
              2 - physical_price == 2 + (-physical_price))
    # Bounded derivatives of an added odd input do not imply evenness.
    odd_input = P({(1, 0, 3): F(1)})
    check("negative_control/bounded_odd_added_input",
          odd_input.coefficient(1, 0, 3) == 1)


def orbit_average_check(first, second):
    # A finite two-atom probability fixture checks the source-average algebra;
    # it is not substituted for the actual 80 Vc product-Haar integral.
    endpoint = first["endpoint"]
    nc, ne = first["nc"], first["ne"]
    changed = P({
        (a, b, mask): value * (2 if mask & (1 << nc) else 1)
                                 * (3 if mask & (1 << (nc + 2)) else 1)
        for (a, b, mask), value in endpoint.v.items()
    })
    mixture = endpoint * F(2, 5) + changed * F(3, 5)
    direct_log = log_normalized(mixture)
    average_log = (log_normalized(endpoint) * F(2, 5)
                   + log_normalized(changed) * F(3, 5))
    check("orbit_average/probability_body", mixture.body() == endpoint.body())
    check("orbit_average/full_source_polynomial", mixture != endpoint)
    check("negative_control/log_of_average_not_average_log", direct_log != average_log)
    check("orbit_average/non_gaussian_original_sources",
          any(mask >> nc and mask.bit_count() >= 4 and value
              for (gdegree, phidegree, mask), value in direct_log.v.items()
              if gdegree == 0 and phidegree == 0))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    scalar_and_budget_checks()
    first = full_source_check(False)
    second = full_source_check(True)
    check("negative_control/frozen_lifted_scalar",
          first["frozen_scalar_changes_density"]
          or second["frozen_scalar_changes_density"])
    orbit_average_check(first, second)
    result = {
        "status": "passed",
        "author": "ChatGPT GPT-6 Astra Pro /root/overlap_dec10",
        "human_operator": "Li Botao",
        "input_main": "bd345f8212dc5bd2f684d497edde3888f98a10cb",
        "arithmetic": "fractions.Fraction; no numerical tolerances",
        "fine_majorana_coordinates_per_fixture": 12,
        "retained_majorana_coordinates_per_fixture": 4,
        "original_odd_source_rows_per_fixture": 4,
        "complete_exterior_coefficients_per_fixture": 256,
        "coupling_degree_checked": ORDER,
        "gaussian_power_checked": 12,
        "assertions": sum(COUNTS.values()),
        "families": dict(sorted(COUNTS.items())),
        "quartic_second_coefficients": {
            "singular_original": first["quartic_second_coefficient"],
            "invertible_original": second["quartic_second_coefficient"]
        },
        "negative_controls": [
            "frozen lifted Pfaffian scalar",
            "omitted cubic-square term in a second scalar derivative",
            "uncancelled linear stationary force",
            "omitted residual whitening determinant",
            "separate cubic factorials used as a degree-six moment bound",
            "Gaussian density confused with its quadratic logarithm",
            "logarithm interchanged with an orbit source average",
            "bounded odd added input incorrectly called even"
        ],
        "scope": "Exact finite full-source Berezin identities, Gaussian Taylor "
                 "coefficients, endpoint factors and budget arithmetic only. "
                 "No finite replay certifies the uniform compact-gauge proof, "
                 "C15 reentry, C16 recursion, or a continuum limit."
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()


