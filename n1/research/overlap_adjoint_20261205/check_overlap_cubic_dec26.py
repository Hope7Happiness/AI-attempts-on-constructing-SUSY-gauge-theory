"""Finite checks for the alternating coefficient and generation through five.

The rank lower bounds use reduction of Gaussian rational entries at
i = 469 in F_1009, clearing nonzero scalar row factors. No samples
establish analytic estimates or a dimension of the interacting quotient.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha1
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod
from pathlib import Path
import re
import unittest

P, I = 1009, 469
HALF = pow(2, -1, P)
PINS = {
    "overlap_cubic_columns_dec26.md": "9bff64316881f4171cb42c547ecae0c6d7ffc640",
    "overlap_cubic_response_dec26.md": "3a71fd8ea02fc89c7c70db7bebec124a8efd65ac",
    "overlap_cubic_coefficient_dec26.md": "5ef98bbbccf89d5a6b9372edb1aeba3d74eadfd1",
    "overlap_cubic_free_dec26.md": "cdc484029482ca828068618869083b2abf31f522",
    "overlap_cubic_transfer_dec26.md": "6f13d2be78c429b30bcdad94ad9b430f1252cc27",
    "overlap_cubic_generation_dec26.md": "24f73b8d3d96abf7bcd961073323e04b9f25583e",
    "overlap_cubic_rotations_dec26.md": "761076e776bd379ccd248d98130a9c9072e2fe91",
    "overlap_cubic_locality_dec26.md": "4d39f60869169d39366f34ac735f30bb0172b370",
}


def blob(path):
    data = path.read_bytes()
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def matrix(n, entry):
    return tuple(tuple(entry(i, j) % P for j in range(n)) for i in range(n))


def times(c, a):
    return matrix(len(a), lambda i, j: c * a[i][j])


def add(*args):
    return matrix(len(args[0]), lambda i, j: sum(a[i][j] for a in args))


def mul(a, b):
    return matrix(len(a), lambda i, j: sum(a[i][k] * b[k][j] for k in range(len(a))))


def transpose(a):
    return tuple(zip(*a, strict=True))


def block(a, b, c, d):
    return tuple(row + col for row, col in zip(a + c, b + d, strict=True))


def unit(n):
    return matrix(n, lambda i, j: int(i == j))


def basis(n, i):
    return tuple(int(j == i) for j in range(n))


def sign(order):
    return (-1) ** sum(x > y for x, y in combinations(order, 2))


def determinant(a):
    return sum(sign(perm) * prod(a[i][j] for i, j in enumerate(perm))
               for perm in permutations(range(len(a)))) % P


def entries(a):
    return {(i, j): v for i, row in enumerate(a) for j, v in enumerate(row) if v}


def rank(rows):
    """Exact elimination on sparse rows with any sortable column labels."""
    pivots = {}
    for data in rows:
        row = {j: c % P for j, c in data.items() if c % P}
        while row:
            i = min(row)
            if i not in pivots:
                inv = pow(row[i], -1, P)
                pivots[i] = {j: c * inv % P for j, c in row.items()}
                break
            x = row[i]
            for j, y in pivots[i].items():
                v = (row.get(j, 0) - x * y) % P
                if v:
                    row[j] = v
                else:
                    row.pop(j, None)
    return len(pivots)


def epsilon(i, j, k):
    if len({i, j, k}) < 3:
        return 0
    return sign((i, j, k))


SPIN = range(4)
PAIRS = tuple(combinations(SPIN, 2))
SQUARES = tuple(combinations_with_replacement(SPIN, 2))
AXES = tuple(basis(4, i) for i in SPIN)
DIRECTIONS = AXES + tuple(tuple(int(a in (i, j)) for a in SPIN) for i, j in PAIRS)
Z = times(0, unit(2))
SIGMA = (((0, 1), (1, 0)), ((0, -I), (I, 0)), ((1, 0), (0, -1)))
GAMMA = tuple(block(Z, times(-I, s), times(I, s), Z) for s in SIGMA) + (
    block(Z, unit(2), unit(2), Z),)
EPS = ((0, 1), (-1, 0))
C = block(EPS, Z, Z, times(-1, EPS))
CI = times(-1, C)


def slash(n):
    return add(*(times(n[i], GAMMA[i]) for i in SPIN))


def prop(n):
    # The fixed nonzero scalar 1/(pi^2 |n|^4) is omitted for rank tests.
    return mul(slash(n), CI)


def wedge2(a):
    def minor(p, q):
        i, j = PAIRS[p]
        k, l = PAIRS[q]
        return a[i][k] * a[j][l] - a[i][l] * a[j][k]
    return matrix(6, minor)


def maxwell(n):
    length2 = sum(x*x for x in n)
    inv = pow(length2, -1, P)
    reflection = matrix(4, lambda i, j: int(i == j) - 2*n[i]*n[j]*inv)
    return times(4*inv**2, wedge2(reflection))


def ordered_3(spins):
    return tuple(sorted(spins))


def stencil(slots):
    """Ordered Grassmann coefficients of the alternating color polynomial."""
    out = defaultdict(int)
    for colors in permutations(range(3)):
        word = tuple(zip(colors, slots, strict=True))
        out[tuple(sorted(word))] += sign(colors)*sign(word)
    return {k: v % P for k, v in out.items() if v % P}


def vary_bilinear(a, alpha):
    """Both leg changes, with the color action in current, first, second order."""
    out = defaultdict(int)
    for i, l, k in permutations(range(3)):
        for spin in range(2):
            for row in range(2):
                slots = [(l, 0), (l, 1)]
                slots[row] = (k, spin)
                word = ((i, alpha), *slots)
                out[tuple(sorted(word))] += epsilon(i, k, l) * a[row][spin] * sign(word)
    return {k: v % P for k, v in out.items() if v % P}


def spin_coeff(a, alpha):
    result = defaultdict(int)
    for value, suffix in ((-a[1][0], (0, 0)), (a[0][0]-a[1][1], (0, 1)),
                          (a[0][1], (1, 1))):
        result[ordered_3((alpha, *suffix))] += value
    return {k: v % P for k, v in result.items() if v % P}


def expand_stencils(coeffs):
    result = defaultdict(int)
    for slots, coeff in coeffs.items():
        for term, v in stencil(slots).items():
            result[term] += coeff*v
    return {k: v % P for k, v in result.items() if v % P}


def plane_block(i, j, start):
    a = mul(GAMMA[i], GAMMA[j])
    return matrix(2, lambda u, v: a[start+u][start+v])


def two_slot(n, i, j, sym):
    # Hessian of a quadratic on a single color, or directed skew coefficient.
    return matrix(n, lambda k, l: int((k, l) == (i, j))
                  + (1 if sym else -1) * int((k, l) == (j, i)))


def bianchi(axis, plane):
    """Project out the average of each cyclic triple."""
    i, j = PAIRS[plane]
    row = {(axis, plane): 1}
    if axis not in (i, j):
        indices = tuple(sorted((axis, i, j)))
        for a in indices:
            b, c = (x for x in indices if x != a)
            pos = (a, PAIRS.index((b, c)))
            row[pos] = (row.get(pos, 0)
                        - pow(3, -1, P)*sign((axis, i, j))*sign((a, b, c))) % P
    return row


class Cubic(unittest.TestCase):
    def test_sources(self):
        base = Path(__file__).resolve().parent
        count = 0
        for name, pin in PINS.items():
            path = base / name
            self.assertEqual(blob(path), pin, name)
            refs = re.findall(r"\]\((overlap_\w+\.md)\)\s+\*\*([a-f0-9]{40})\*\*",
                              path.read_text())
            count += len(refs)
            for ref, expected in refs:
                self.assertEqual(blob(base / ref), expected, ref)
        self.assertEqual(count, 115)

    def test_clifford_color_and_direction(self):
        self.assertTrue(all(P % d for d in range(2, 32)))
        self.assertEqual((I*I) % P, P-1)
        self.assertEqual(mul(C, CI), unit(4))
        self.assertEqual(mul(mul(GAMMA[0], GAMMA[1]), mul(GAMMA[2], GAMMA[3])),
                         block(unit(2), Z, Z, times(-1, unit(2))))
        for i, j in product(SPIN, repeat=2):
            self.assertEqual(add(mul(GAMMA[i], GAMMA[j]), mul(GAMMA[j], GAMMA[i])),
                             times(2 * int(i == j), unit(4)))
        for n in DIRECTIONS:
            s = prop(n)
            self.assertEqual(s, transpose(s))
            self.assertNotEqual(determinant(s), 0)
            self.assertTrue(all(s[i][j] == 0 for i, j in product(SPIN, repeat=2)
                                if i//2 == j//2))
        t = [times(-I*HALF, a) for a in SIGMA]
        for i, j in product(range(3), repeat=2):
            comm = add(mul(t[i], t[j]), times(-1, mul(t[j], t[i])))
            self.assertEqual(comm, add(*(times(epsilon(i, j, k), t[k]) for k in range(3))))
            trace = sum(mul(t[i], t[j])[k][k] for k in range(2))
            self.assertEqual(-trace*HALF % P, int(i == j)*pow(4, -1, P) % P)
        self.assertEqual(-(-2*I)*(I*HALF)*(-I) % P, I)
        self.assertEqual(4*I*(-I) % P, 4)
        for k in (*AXES, (1, 2, 3, 4), (2, -3, 4, 1)):
            norm = sum(x*x for x in k)
            inv = pow(norm, -1, P)
            for mu, rho in PAIRS:
                curl = [(-I)*(k[mu]*int(rho == a)-k[rho]*int(mu == a)) for a in SPIN]
                res = []
                for a in SPIN:
                    # - M_0^{-1} M_1 has the marked spin on its row.
                    leg = times(-1, mul(times(-2*I*inv, slash(k)),
                                        times(I*HALF*(-I), GAMMA[a])))
                    res.append(times(curl[a]*4*inv, leg))
                expected = times(4*inv**2, mul(slash(k),
                    add(times(k[mu], GAMMA[rho]), times(-k[rho], GAMMA[mu]))))
                self.assertEqual(add(*res), expected)
        # A directed k=e_1, plane 12 fixture distinguishes the column and its reversal.
        self.assertEqual(times(4, mul(GAMMA[0], GAMMA[1]))[0][0], 4*I % P)
        self.assertNotEqual(mul(GAMMA[0], GAMMA[1]), mul(GAMMA[1], GAMMA[0]))

    def test_fourier_curls(self):
        for n in (*DIRECTIONS, (3, 5, -1, 7)):
            r = sum(x*x for x in n)
            inv = pow(r, -1, P)
            h = matrix(4, lambda i, j: 2*inv**2*(int(i == j)-4*n[i]*n[j]*inv))
            for p, (i, j) in enumerate(PAIRS):
                # Double curl, taking the second derivative at the other point.
                for q, (u, v) in enumerate(PAIRS):
                    c = (h[i][u]*(j == v)-h[i][v]*(j == u)
                         - h[j][u]*(i == v)+h[j][v]*(i == u))
                    self.assertEqual(c % P, maxwell(n)[p][q])
                # Inverse transform of k_a k_b / |k|^4, pi^2 removed.
                d = matrix(4, lambda a, b: pow(8*r, -1, P)
                           * (int(a == b)-2*n[a]*n[b]*inv))
                actual = add(*(add(times(4*d[a][i], mul(GAMMA[a], GAMMA[j])),
                                   times(-4*d[a][j], mul(GAMMA[a], GAMMA[i])))
                               for a in SPIN))
                expect = times(inv, add(mul(GAMMA[i], GAMMA[j]),
                                        times(-n[i]*inv, mul(slash(n), GAMMA[j])),
                                        times(n[j]*inv, mul(slash(n), GAMMA[i]))))
                self.assertEqual(actual, expect)
            self.assertEqual(mul(maxwell(n), maxwell(n)), times(16*inv**4, unit(6)))

    def test_spin_multiplicities_and_directed_triples(self):
        triples = tuple(combinations_with_replacement(range(2), 3))
        for spins in triples:
            terms = stencil(spins)
            divisor = prod(factorial(spins.count(i)) for i in set(spins))
            self.assertEqual(len(terms)*divisor, 6)
            self.assertEqual(set(terms.values()), {divisor})
            for perm in permutations(spins):
                self.assertEqual(stencil(perm), terms)
        for i, j, alpha in product(range(2), repeat=3):
            m = matrix(2, lambda u, v: int((i, j) == (u, v)))
            self.assertEqual(vary_bilinear(m, alpha),
                             expand_stencils(spin_coeff(m, alpha)))
        self.assertEqual(F(8, 9)**2*F(7, 9)**2, F(3136, 6561))
        for start in (0, 2):
            rows = []
            for alpha, (i, j) in product(range(2), ((1, 2), (0, 2))):
                a = plane_block(i, j, start)
                row = spin_coeff(a, alpha)
                self.assertEqual(vary_bilinear(a, alpha), expand_stencils(row))
                rows.append(tuple(row.get(k, 0) for k in triples))
            self.assertEqual(rows, [tuple(v % P for v in row) for row in
                             ((-I, 0, I, 0), (-1, 0, -1, 0),
                              (0, -I, 0, I), (0, -1, 0, -1))])
            self.assertEqual(determinant(rows), 4)
            self.assertEqual(rank(dict(enumerate(row)) for row in rows), 4)

    def test_triple_crossings(self):
        # Contract slot s with each permitted slot at the second mark.
        # Move the matched color to the last open X for XXX,XX, and to
        # the first (F) position for XXX,FX. Include the odd label sign.
        for second, target in enumerate((3, -3, -3)):
            acc = defaultdict(int)
            for colors in permutations(range(3)):
                for s in range(3):
                    rest = colors[:s] + colors[s+1:]
                    if second == 2:
                        out = (colors[s], *rest)
                        parity = -(-1)**(2-s)
                    else:
                        out = (*rest, colors[s])
                        parity = (-1)**(2-s+second)
                    acc[out] += sign(colors)*parity
            self.assertEqual(acc, {c: target*sign(c) for c in permutations(range(3))})
        # Compare the four direct exterior contractions with A S B.
        for n in DIRECTIONS:
            s = prop(n)
            for (i, j), (k, l) in product(PAIRS, repeat=2):
                a, b = two_slot(4, i, j, False), two_slot(4, k, l, False)
                crossed = defaultdict(int)
                for u, v in product(range(2), repeat=2):
                    left, right = (i, j), (k, l)
                    crossed[left[1-u], right[1-v]] += (-1)**(1-u+v)*s[left[u]][right[v]]
                self.assertEqual({k: v % P for k, v in crossed.items() if v % P},
                                 entries(mul(mul(a, s), b)))

    def test_all_odd_coordinates(self):
        projections = [bianchi(m, p) for m in SPIN for p in range(6)]
        self.assertEqual(rank(projections), 20)
        for i, j, k in combinations(SPIN, 3):
            row = defaultdict(int)
            for m, p, c in ((i, (j, k), 1), (j, (i, k), -1), (k, (i, j), 1)):
                for pos, v in bianchi(m, PAIRS.index(p)).items():
                    row[pos] += c*v
            self.assertFalse(any(v % P for v in row.values()))
        fx, df, mixed = [], [], []
        for m, n in enumerate(AXES):
            s = prop(n)
            for p, alpha, (beta, gamma) in product(range(6), SPIN, PAIRS):
                rest = {gamma: s[alpha][beta], beta: -s[alpha][gamma]}
                fx.append({(p, m, spin): -v for spin, v in rest.items()})
                df.append({(pos, spin): coeff*v for spin, v in rest.items()
                           for pos, coeff in bianchi(m, p).items()})
            for offset in (0, 2):
                a, b = 2-offset, 3-offset
                for u in ((offset,), (offset+1,), (offset, offset+1)):
                    row = defaultdict(int)
                    for i, j, k in product(u, repeat=3):
                        row[ordered_3((i, j, b))] += 3*s[k][a]
                        row[ordered_3((i, j, a))] -= 3*s[k][b]
                    mixed.append(row)
        self.assertEqual((rank(fx), rank(df), rank(mixed)), (96, 80, 12))
        same = []
        for offset, alpha, plane in product((0, 2), range(2), ((1, 2), (0, 2))):
            a = plane_block(*plane, offset)
            same.append({tuple(i+offset for i in slots): v
                         for slots, v in spin_coeff(a, alpha).items()})
        self.assertEqual(rank(same), 8)
        self.assertEqual(rank(mixed+same), 20)
        self.assertEqual(rank(fx)+rank(df)+rank(mixed+same), 196)

    def test_curvature_coordinates(self):
        fxx, fdf = [], []
        sym = [two_slot(6, i, j, True)
               for i, j in combinations_with_replacement(range(6), 2)]
        for m, n in enumerate(AXES):
            s, c = prop(n), maxwell(n)
            for p, (i, j), alpha in product(range(6), SQUARES, SPIN):
                u = (i,) if i == j else (i, j)
                row = defaultdict(int)
                for a, b, k in product(u, repeat=3):
                    row[p, min(a, b), max(a, b)] += 3*s[k][alpha]
                fxx.append(row)
            matrices = []
            for a in sym:
                left = mul(a, c)
                for b in sym:
                    coeff = entries(mul(left, b))
                    matrices.append(coeff)
                    row = defaultdict(int)
                    for (p, q), v in coeff.items():
                        for pos, w in bianchi(m, q).items():
                            row[p, pos] += v*w
                    fdf.append(row)
            self.assertEqual(rank(matrices), 36)
        self.assertEqual((rank(fxx), rank(fdf)), (60, 120))

    def test_both_two_derivative_blocks(self):
        skew = [two_slot(4, i, j, False) for i, j in PAIRS]
        second, first = [], []
        for n in DIRECTIONS:
            # |n| is immaterial to rank. The scalar denominator is common
            # to both terms in the row for the differentiated mark.
            s = times(-1, prop(n))
            taylor = {(i, j): n[i]*n[j]*(HALF if i == j else 1) for i, j in SQUARES}
            taylor = {k: v for k, v in taylor.items() if v}
            matrices = []
            for a, b in product(skew, repeat=2):
                coeff = entries(mul(mul(a, s), b))
                matrices.append(coeff)
                second.append({(0, i, j, axis): v*w for (i, j), v in coeff.items()
                               for axis, w in taylor.items()})
            self.assertEqual(rank(matrices), 16)
            if n not in AXES:
                continue
            for m, b in product(SPIN, skew):
                # Derivative on the first argument at r=-n, |n|=1.
                ds = add(prop(AXES[m]), times(-4*n[m], prop(n)))
                sb, dsb = mul(s, b), mul(ds, b)
                for alpha, beta in product(SPIN, repeat=2):
                    row = defaultdict(int)
                    for delta in SPIN:
                        for axis, w in taylor.items():
                            row[0, alpha, delta, axis] += dsb[beta][delta]*w
                        for j, w in enumerate(n):
                            i1, i2 = 4*m+beta, 4*j+delta
                            if i1 != i2 and w:
                                row[1, min(i1, i2), max(i1, i2)] -= (
                                    sb[alpha][delta]*sign((i1, i2))*w)
                    first.append(row)
        self.assertEqual(rank(second), 160)
        self.assertEqual(rank({k: v for k, v in r.items() if k[0]} for r in first), 120)
        self.assertEqual(rank(second+first), 280)

    def test_scaling_and_margins(self):
        w = F(9, 2)
        for a, b, d, top in ((F(7, 2), 3, F(7, 2), w), (w, 3, w, w),
                             (w, F(7, 2), 5, 5), (4, 4, 4, 5),
                             (3, 3, 3, 5), (4, 3, 4, 5), (4, 3, 3, 5)):
            m = a+b-d
            self.assertIn(m, (3, 4))
            self.assertLess(m+1, 6)
            self.assertIn(top-d, (0, 1, 2))
            self.assertEqual(a+b-8+4+4-m+(top-d)-top, 0)
            self.assertEqual(4-top+(top-4), 0)
        self.assertEqual(F(1, 2)+1-8+2, -w)
        self.assertEqual(F(1, 2)-w+4, 0)
        self.assertEqual(2*F(29, 10)-4, F(9, 5))
        for eta, zeta, m1, m2 in ((F(1, 3), F(1, 4), F(1, 12), F(31, 40)),
                                  (F(7, 5), F(6, 5), F(1, 5), F(3, 10)),
                                  (F(17, 10), F(3, 2), F(1, 5), F(3, 20))):
            self.assertEqual((eta-zeta, F(29, 10)-2-zeta/2), (m1, m2))
        for top, eta, zeta, margin in ((w, F(7, 5), F(6, 5), 69),
                                       (5, F(17, 10), F(3, 2), 49)):
            self.assertGreater(min(eta, F(9, 5))-top+4, F(1, 2))
            self.assertEqual(zeta-top+4-F(1, 100), F(margin, 100))
            self.assertGreaterEqual(F(margin, 100)-F(1, 20), F(44, 100))
            self.assertEqual(zeta-top+4-F(2, 100), F(margin-1, 100))
        self.assertEqual(2*(F(1, 20)-F(1, 100)), F(2, 25))
        for i, j in ((0, 0), (0, 1), (1, 0)):
            for power, slope in ((3, -4), (6, -6)):
                # absorb (log R)^4 by R only for the time moment
                slope += 2*i
                self.assertLessEqual(slope, -2)
                self.assertLessEqual(power + 2*j + i + 3*slope, 4-2*3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
