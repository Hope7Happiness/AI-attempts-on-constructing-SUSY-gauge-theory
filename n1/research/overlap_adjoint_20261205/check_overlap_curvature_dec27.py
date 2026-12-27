#!/usr/bin/env python3
"""Finite checks on the curvature detector and current projection, Issue 305.

Li Botao, operator. OpenAI Codex GPT-6 /root. Exact algebra only.
The cutoff and period estimates are in the two proof notes.
"""

from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod
from pathlib import Path
import re
from random import Random
import unittest


ROOT = Path(__file__).resolve().parent
PINS = {
    "gauge": "69042975e1d9bbeacd82ed3324b76ff3aa3908df",
    "gauge_review": "c2c866ee7ceef64840491501d7d5e54a961c0602",
    "projection": "dc0b08dd826d19f136e698d31c973742f24b7e44",
    "projection_review": "717a8e9b33af42afac4830668b2e84405d514f80",
}


def blob(file):
    data = (ROOT / file).read_bytes()
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def sign(p):
    return (-1)**sum(i > j for i, j in combinations(p, 2))


D = range(4)
PAIRS = list(combinations(D, 2))
MON = list(combinations_with_replacement(range(6), 2))
GROUP = [(p, s) for p in permutations(D) for s in product((-1, 1), repeat=4)
         if sign(p) == prod(s)]
KLEIN = [(p, s) for p, s in GROUP if sign(p) == 1 and all(p[p[i]] == i for i in D)]
DIAG = [(p, s) for p, s in GROUP if p == tuple(D)]


def plane(g, ij):
    p, s = g
    i, j = ij
    order = (p[i], p[j])
    return PAIRS.index(tuple(sorted(order))), s[i]*s[j]*sign(order)


def mono(g, k):
    i, j = MON[k]
    a, x = plane(g, PAIRS[i])
    b, y = plane(g, PAIRS[j])
    return MON.index(tuple(sorted((a, b)))), x*y


def apply(g, v):
    y = [0]*21
    for k, x in enumerate(v):
        if x:
            i, s = mono(g, k)
            y[i] += x*s
    return y


def projector(k):
    # 192 times the difference of the two normalized averages.
    v = [0]*21
    for group, m in ((KLEIN, 6), (GROUP, -1)):
        for g in group:
            i, s = mono(g, k)
            v[i] += s*m
    return v


def star(i):
    p = PAIRS[i]
    r = tuple(k for k in D if k not in p)
    return PAIRS.index(r), sign(p+r)


def traces(g):
    p, s = g
    v = sum(s[i] for i in D if p[i] == i)
    h = a = 0
    for k, ij in enumerate(PAIRS):
        i, x = plane(g, ij)
        j, y = star(i)
        h += x*(i == k)
        a += x*y*(j == k)
    return v, h, a


def rank(rows):
    pivots = {}
    for row in rows:
        x = list(map(Q, row))
        for i in range(len(row)):
            if not x[i]:
                continue
            if i not in pivots:
                pivots[i] = [a/x[i] for a in x]
                break
            x = [a-x[i]*b for a, b in zip(x, pivots[i], strict=True)]
    return len(pivots)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def times(matrix, x):
    return [dot(row, x) for row in matrix]


def square(i, duality):
    j, s = star(i)
    return [int(p == q and p in (i, j)) + 2*s*duality*int({p, q} == {i, j})
            for p, q in MON]


def difference(i, j, duality):
    return [x-y for x, y in zip(square(i, duality), square(j, duality), strict=True)]


def jet(v, curvature, tangent):
    return dot(v, [curvature[i]*tangent[j]+tangent[i]*curvature[j] for i, j in MON])


class Curvature(unittest.TestCase):
    def test_pins(self):
        refs = set()
        for name, digest in PINS.items():
            path = f"overlap_curvature_{name}_dec27.md"
            self.assertEqual(blob(path), digest, name)
            doc = (ROOT / path).read_text()
            self.assertIn("693327be07b624cd7c98344da10f6c6bab533fbb", doc)
            if name.endswith("_review"):
                self.assertIn(PINS[name[:-7]], doc)
                self.assertIn("ACCEPT", doc)
            links = re.findall(r"\]\(([^):]+\.(?:md|py|json))\)\s+\*\*([0-9a-f]{40})\*\*", doc)
            for ref, pin in links:
                self.assertEqual(blob(ref), pin, ref)
                refs.add(ref)
            if name in ("gauge", "projection"):
                self.assertEqual(len(links), {"gauge": 18, "projection": 24}[name])
        self.assertGreaterEqual(len(refs), 30)

    def test_characters(self):
        for group, dim in ((DIAG, [9,8,4,2]), (KLEIN, [6,2,1,2]), (GROUP, [2,2,1,2])):
            chars = []
            for g in group:
                v, h, _ = traces(g)
                c = sum(x for k in range(21) for i, x in [mono(g, k)] if i == k)
                chars.append((c, (2+2*v+h)*v, (2+v)*v, 2+v))
            self.assertEqual([Q(sum(row), len(group)) for row in zip(*chars)], dim)
        for r in (-1, 1):
            chars = []
            for g in GROUP:
                v, h, d = traces(g)
                self.assertEqual((h+r*d) % 2, 0)
                a = (h+r*d)//2
                chars.append((h*v, h*v*v, h*v*v, (h-1)*v*v,
                              (1+a)*(h-1), (1+a)*h, v*v))
            self.assertEqual([Q(sum(row), 192) for row in zip(*chars)], [0,2,2,1,0,1,1])

    def test_curvature(self):
        self.assertEqual([len(g) for g in (DIAG, KLEIN, GROUP)], [8,32,192])
        P = [projector(k) for k in range(21)]
        self.assertEqual(rank(P), 4)
        for k, x in enumerate(P):
            self.assertEqual(times(P, x), [192*y for y in x])
            for g in GROUP:
                i, s = mono(g, k)
                self.assertEqual(apply(g, x), [s*y for y in P[i]])
        dual = [difference(i, 2, r) for i in (0, 1) for r in (-1, 1)]
        self.assertEqual(rank(dual), 4)
        # Evaluate the first variation on the two Hodge eigenspaces separately.
        for i, r in product((0, 1), (-1, 1)):
            x = difference(i, 2, r)
            self.assertEqual(times(P, x), [192*y for y in x])
            j, s = star(i)
            F = [Q(int(k == i)+r*s*int(k == j), 2) for k in range(6)]
            other = [Q(int(k == i)-r*s*int(k == j), 2) for k in range(6)]
            self.assertEqual(jet(x, F, F), 2)
            self.assertEqual(jet(x, F, other), 0)
            self.assertEqual(jet(x, other, F), 0)

    def test_null_rows_and_transport(self):
        a = [[1,0,1,0,0], [0,1,0,1,0], [0,0,1,0,1], [0,0,0,0,1]]
        cols = list(combinations(range(5), 4))
        minor = [sum(sign(p)*prod(a[i][c[p[i]]] for i in D) for p in permutations(D))
                 for c in cols]
        self.assertEqual(minor, [0,1,0,-1,0])
        self.assertEqual(rank(a), 4)
        self.assertEqual(times(a, [0,1,0,-1,0]), [0]*4)
        # Adversarial shears of the microscopic rows and both orderings of q.
        # The gauge covector acts on the common four-dimensional reference space.
        rng = Random(3052717)
        controls = [0]*3
        for n in range(1, 81):
            rows = [[Q(int(i == j)) for j in D] for i in D]
            for _ in range(8):
                i, j = rng.sample(list(D), 2)
                x = Q(rng.choice((n,-n,1,-1)), rng.randint(1,5))
                rows[i] = [rows[i][k]+x*rows[j][k] for k in D]
            self.assertEqual(rank(rows), 4)
            a4, Z, q = Q(1,(1+n)**4), Q(3*n,2), 1+Q((-1)**n,n+1)
            col = [a4*t/(Z*q) for t in rows[3]]
            J = [Q(rng.randint(-17,17)) for _ in D]
            if not dot(col, J):
                J = col[:]
            value = dot(col, J)
            kernel = [[int(i == j)-J[i]*col[j]/value for j in D] for i in D]
            self.assertEqual(rank(kernel), 3)
            self.assertEqual(times(kernel, J), [0]*4)
            for x in zip(*kernel):
                self.assertEqual(times(kernel, x), list(x))
                self.assertEqual(dot(rows[3], x), 0)
            for _ in range(6):
                V = [rng.randint(-9,9) for _ in D]
                _, _, f, g = times(rows, V)
                c = dot(col, V)
                # Gauge test with nonzero response, and a different joint output.
                gauge = Q((-1)**n, 1+n)
                self.assertEqual(a4*g*gauge/(Z*q*gauge), c)
                X, Y, sec, cur = (rng.randint(-13,13) for _ in D)
                resid = a4*(f*X+g*Y)+sec-c*(-Z*(X-q*Y)+cur)
                pure = a4*(f+g/q)*X+sec-c*cur
                self.assertEqual(resid, pure)
                controls[0] += resid != a4*(f-g/q)*X+sec-c*cur
                controls[1] += resid != a4*(f+g)*X+sec-c*cur
                controls[2] += resid != a4*(f+g/q)*X+sec
        self.assertTrue(all(k > 320 for k in controls), controls)

    def test_charge_and_hit(self):
        # Trace of each character product on the cyclic group of order four.
        roots = ((1,0), (0,1), (-1,0), (0,-1))
        def phase(i, j, k):
            x, y = roots[i % 4]
            u, v = roots[j % 4]
            m, n = roots[k % 4]
            return (x*u-y*v)*m-(x*v+y*u)*n, (x*u-y*v)*n+(x*v+y*u)*m
        for a, b, c in product(D, repeat=3):
            value = [sum(z) for z in zip(*(phase(a*i,b*i,c*i) for i in D))]
            self.assertEqual(value, [4*int((a+b+c) % 4 == 0), 0])
        # Mixed products can pair even if no single spectator has the right charge.
        self.assertEqual(sum(phase(i,i,2*i)[0] for i in D), 4)
        for n in range(1, 12):
            for j in range(n+1):
                for m in range(4):
                    w = Q(9,2) - (n-j) - Q(j,2) - m
                    self.assertEqual(w >= 4, n == j == 1 and m == 0)
        for e, eta in product((Q(0), Q(1,100)), repeat=2):
            for start, fine in ((Q(1,2)+eta,-1+2*eta),
                                (-Q(3,2)+2*e+3*eta,-1+2*e+4*eta)):
                self.assertLess(start, Q(11,20))
                self.assertLessEqual(fine, -Q(1,20))

    def test_antiperiodic_difference(self):
        rng = Random(1186)
        for n in range(2, 34):
            f, x, y = [[rng.randrange(-10,11) for _ in range(n)] for _ in range(3)]

            def diff(v, i):
                return (v[(i+1) % n]*(-1 if i+1 == n else 1)
                        - v[(i-1) % n]*(-1 if i == 0 else 1))

            z = [x[i]*y[i] for i in range(n)]
            self.assertEqual(sum(diff(f,i)*z[i]+f[i]*diff(z,i) for i in range(n)), 0)
        # A centered lattice difference has no exact unshifted product rule.
        self.assertNotEqual(diff(z,1), x[1]*diff(y,1)+diff(x,1)*y[1])


if __name__ == "__main__":
    unittest.main(verbosity=2)
