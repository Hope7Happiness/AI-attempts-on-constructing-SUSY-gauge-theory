#!/usr/bin/env python3
"""Exact finite joint overlap stress/source checks; standard library only.

Finite fixtures audit algebra and signs, not continuum or compact-gauge bounds.
Every exterior coefficient is retained. All commuting stress coefficients of
total degree at most four are retained.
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
    """Two commuting sources and the complete ordered exterior algebra."""
    __slots__ = ("v",)

    def __init__(self, value=0):
        if isinstance(value, P):
            self.v = value.v
        elif isinstance(value, dict):
            self.v = {k: F(v) for k, v in value.items()
                      if v and k[0] + k[1] <= ORDER}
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
                if a + b + c + d > ORDER:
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
        for j in range(ORDER + 1 - i):
            for mask in range(1 << exterior_count):
                check(label, a.coefficient(i, j, mask) == b.coefficient(i, j, mask))


def charged_fixture(invertible=False):
    cf = zeros(6)
    for i in range(0, 6, 2):
        cf[i][i + 1], cf[i + 1][i] = P(1), P(-1)
    cc = matrix([[0, 1], [-1, 0]])
    # Q=sqrt(3)J; three complete two-coordinate blocks give QQ^T=1.
    j = matrix([[F(1, 3), 0, F(1, 3), 0, F(1, 3), 0],
                [0, F(1, 3), 0, F(1, 3), 0, F(1, 3)]])
    if invertible:
        d = identity(6)
    else:
        d = zeros(6)
        # K^2=-1, K^T=-K and KC+CK=0 on the last four coordinates.
        k = matrix([[0, 0, 1, 0], [0, 0, 0, -1],
                    [-1, 0, 0, 0], [0, 1, 0, 0]])
        dg = madd(mscale(identity(4), F(9, 25)), mscale(k, F(12, 25)))
        for u in range(4):
            for v in range(4):
                d[u + 2][v + 2] = dg[u][v]
    chir = matrix([[int(i == j) * (1 if i < 4 else -1)
                    for j in range(6)] for i in range(6)])
    rows = matrix([[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0],
                   [0, 0, 1, 0, F(1, 2), 0],
                   [0, 0, 0, 1, 0, F(2, 3)]])
    if invertible:
        rows[2][0] = P(F(1, 5))
        rows[3][1] = P(F(-2, 7))
    b1, b2 = zeros(6), zeros(6)
    for a, b, value in [(0, 1, F(1, 3)), (0, 2, F(1, 7)),
                         (1, 3, F(-1, 5)), (4, 5, F(2, 11))]:
        b1[a][b], b1[b][a] = P(value), P(-value)
    for a, b, value in [(0, 4, F(2, 9)), (1, 5, F(-1, 4)),
                         (2, 3, F(3, 10)), (0, 1, F(-1, 8))]:
        b2[a][b], b2[b][a] = P(value), P(-value)
    return cf, cc, j, d, chir, rows, b1, b2


def run_fixture(invertible):
    cf, cc, j, d, chir, rows, b1, b2 = charged_fixture(invertible)
    nf, nc, ne = len(cf), len(cc), len(rows)
    check("normalization/coisometry", flat_equal(mscale(mmul(j, trans(j)), 3), identity(nc)))
    check("half_overlap/gw", flat_equal(madd(mmul(chir, d), mmul(d, chir)),
                                        mscale(mmul(mmul(d, chir), d), 2)))
    check("half_overlap/circle", flat_equal(madd(d, trans(d)),
                                            mscale(mmul(trans(d), d), 2)))
    check("majorana/transpose", flat_equal(mmul(trans(d), cf), mmul(cf, d)))
    check("negative_control/wrong_half", not flat_equal(
        madd(mmul(chir, mscale(d, 2)), mmul(mscale(d, 2), chir)),
        mscale(mmul(mmul(mscale(d, 2), chir), mscale(d, 2)), 2)))
    l = madd(d, mscale(mmul(trans(j), j), 3))
    g = rational_inverse(l)
    cfi = rational_inverse(cf)
    t1, t2 = mmul(cfi, b1), mmul(cfi, b2)
    check("noncommuting/actual_orders", not flat_equal(mmul(t1, t2), mmul(t2, t1)))
    stress = madd(mscale(t1, tau(0)), mscale(t2, tau(1)))
    gt, term = g, g
    for n in range(1, ORDER + 1):
        term = mmul(mmul(g, stress), term)
        gt = madd(gt, term)
    lt = madd(l, mscale(stress, -1))
    check("neumann/left_inverse", flat_equal(mmul(lt, gt), identity(nf)))
    check("neumann/right_inverse", flat_equal(mmul(gt, lt), identity(nf)))
    a, at = mmul(cf, l), mmul(cf, lt)
    check("majorana/marked_skew", flat_equal(trans(at), mscale(at, -1)))
    pf0, pft = pf(a), pf(at)
    check("lifted/nonzero_scalar", pf0.body() != 0)
    slog, power = P(), identity(nf)
    gs = mmul(g, stress)
    for n in range(1, ORDER + 1):
        power = mmul(power, gs)
        slog -= trace(power) / (2 * n)
    all_equal("pfaffian/trace_log", pft * inv(pf0), exp(slog), 0)
    literal_log = log_normalized(pft)
    all_equal("pfaffian/literal_log", literal_log, slog, 0)
    # Exact repeated derivatives include factorials from even coefficients.
    for n in range(1, ORDER + 1):
        pp = identity(nf)
        for _ in range(n):
            pp = mmul(pp, mmul(g, t1))
        target = -F(factorial(n - 1), 2) * trace(pp).body()
        check("repeated_stress/trace_derivative",
              factorial(n) * literal_log.coefficient(n, 0) == target)
    mixed_g = madd(mmul(mmul(mmul(mmul(g, t1), g), t2), g),
                   mmul(mmul(mmul(mmul(g, t2), g), t1), g))
    for u in range(nf):
        for v in range(nf):
            check("mixed_stress/two_orders", gt[u][v].coefficient(1, 1)
                  == mixed_g[u][v].body())
    ordered_traces = trace(madd(mmul(mmul(g, t1), mmul(g, t2)),
                                mmul(mmul(g, t2), mmul(g, t1)))).body()
    check("mixed_stress/pfaffian_factor_quarter",
          literal_log.coefficient(1, 1) == -ordered_traces / 4)
    check("negative_control/pfaffian_factor_two",
          ordered_traces != 0 and literal_log.coefficient(1, 1) != -ordered_traces / 2)
    check("negative_control/first_jet_product",
          any(gt[u][v].coefficient(2, 0) for u in range(nf) for v in range(nf)))
    b = mscale(mmul(cc, j), -3) + rows
    # A nonzero absolute scalar contains the literal -9/4 Haar coefficient.
    scalar = tau(0) * (F(7, 5) - F(9, 4)) + tau(1) * F(-2, 3)
    if invertible:
        scalar += tau(0) * F(1, 7) + tau(1) * F(3, 8)
    outer = exp(quadratic(mscale(cc, 3)) + scalar) * F(1, 3)
    direct = direct_berezin(at, b) * outer
    # Independent expansion of the three blocks in the complete Schur formula.
    ac = mscale(mmul(cc, madd(identity(nc),
                   mscale(mmul(mmul(j, gt), trans(j)), -3))), 3)
    m = mscale(mmul(gt, trans(j)), 3)
    fhf = mmul(mmul(mmul(rows, gt), cfi), trans(rows))
    fm = mmul(rows, m)
    full = zeros(nc + ne)
    for u in range(nc):
        for v in range(nc):
            full[u][v] = ac[u][v]
    for u in range(ne):
        for v in range(ne):
            full[nc + u][nc + v] = fhf[u][v]
        for v in range(nc):
            full[nc + u][v] = fm[u][v]
            full[v][nc + u] = -fm[u][v]
    check("majorana/full_source_skew", flat_equal(trans(full), mscale(full, -1)))
    closed = pft * exp(quadratic(full) + scalar) * F(1, 3)
    all_equal("full_berezin/every_coefficient", direct, closed, nc + ne)
    # Complete-square form is checked separately from the three-block form.
    bhb = mmul(mmul(mmul(b, gt), cfi), trans(b))
    square = pft * exp(quadratic(bhb)) * outer
    all_equal("complete_square/every_coefficient", closed, square, nc + ne)
    fine_marked = mmul(cf, madd(d, mscale(stress, -1)))
    direct_fine = direct_berezin(fine_marked, rows) * exp(scalar)
    after_retained = integrate_first_exterior(direct, nc)
    all_equal("block_normalization/all_saturated_coefficients",
              after_retained, direct_fine, ne)
    if not invertible:
        check("saturation/vacuum_zero", direct_fine.coefficient() == 0)
        check("saturation/nonzero_two_source", direct_fine.coefficient(mask=3) != 0)
        check("saturation/not_deleted_after_block",
              after_retained.coefficient(mask=3) == direct_fine.coefficient(mask=3))
    check("absolute_scalar/haar_is_present",
          scalar.coefficient(1, 0) ==
          (F(7, 5) - F(9, 4) + (F(1, 7) if invertible else 0)))
    no_trace_scalar = pf0 * exp(quadratic(full) + scalar) * F(1, 3)
    check("negative_control/omitted_scalar", direct != no_trace_scalar)
    return {"direct": direct, "closed": closed, "fine": direct_fine,
            "after_retained": after_retained, "nc": nc, "ne": ne}


def arithmetic_checks():
    check("primitive_budget/exact", F(3, 16) + F(1, 32) == F(7, 32))
    check("primitive_budget/strict", F(7, 32) < F(1, 4))
    check("neumann_budget/exact", 1 / (1 - F(1, 4)) == F(4, 3))
    for numerator in range(1, 8):
        q = F(numerator, 64)
        check("chunk_budget/safe", q < F(1, 8))
        nmax = 17
        finite_sum = sum((q ** n for n in range(nmax)), F(0))
        check("geometric/first", finite_sum + q ** nmax / (1 - q) == 1 / (1 - q))
        finite_derivative = sum((n * q ** (n - 1) for n in range(1, nmax)), F(0))
        tail_derivative = (nmax * q ** (nmax - 1) / (1 - q)
                           + q ** nmax / (1 - q) ** 2)
        check("geometric/marked", finite_derivative + tail_derivative == 1 / (1 - q) ** 2)
    for r in range(1, ORDER + 1):
        check("coefficient_extraction/factorial", F(factorial(r), 2 * r)
              == F(factorial(r - 1), 2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    arithmetic_checks()
    first = run_fixture(False)
    second = run_fixture(True)
    # Positive finite gauge-mixture fixture; integrate before taking a log.
    direct = first["direct"] * F(1, 3) + second["direct"] * F(2, 3)
    closed = first["closed"] * F(1, 3) + second["closed"] * F(2, 3)
    all_equal("mixed_gauge/full_original_polynomial", direct, closed, 6)
    check("mixed_gauge/lifted_body_positive", direct.body() > 0)
    ld, lc = log_normalized(direct), log_normalized(closed)
    all_equal("mixed_gauge/connected_all_coefficients", ld, lc, 6)
    after_retained = integrate_first_exterior(direct, 2)
    original = first["fine"] * F(1, 3) + second["fine"] * F(2, 3)
    all_equal("original_denominator/full_marked_identity", after_retained, original, 4)
    check("original_denominator/positive_unmarked", original.body() > 0)
    original_normalized = original / original.body()
    all_equal("original_denominator/unchanged",
              after_retained / original.body(), original_normalized, 4)
    check("non_gaussian/full_quartic_retained",
          any(value for (a, b, mask), value in ld.v.items() if mask.bit_count() >= 4))
    check("repeated_stress/nonzero_connected_same_source", ld.coefficient(2, 0) != 0)
    check("mixed_stress/nonzero_connected", ld.coefficient(1, 1) != 0)
    deleted = second["fine"] / second["fine"].body()
    check("negative_control/saturated_summand_deletion", deleted != original_normalized)
    result = {
        "status": "passed",
        "input_main": "bd345f8212dc5bd2f684d497edde3888f98a10cb",
        "human_operator": "Li Botao",
        "author": "ChatGPT GPT-6 Astra Pro /root/overlap_dec10",
        "exact_arithmetic": "fractions.Fraction; no numerical tolerances",
        "stress_total_degree_checked": ORDER,
        "fine_majorana_coordinates_per_fixture": 6,
        "retained_coordinates_per_fixture": 2,
        "original_odd_sources_per_fixture": 4,
        "assertions": sum(COUNTS.values()),
        "families": dict(sorted(COUNTS.items())),
        "negative_controls": [
            "wrong donor half-normalization",
            "factor-two error in the mixed Pfaffian response",
            "first-jet-only stress product",
            "omitted lifted Pfaffian scalar response",
            "deletion of a zero-vacuum saturated gauge summand"
        ],
        "scope": "Finite algebra, signs, absolute scalar and block normalization only; "
                 "not a uniform gauge-integration or continuum certification."
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()


