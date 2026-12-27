#!/usr/bin/env python3
"""Exact finite tests of the two spinor contacts on #305.

Li Botao, operator. OpenAI Codex GPT-6 /root.
No infinite-volume, regularity or scaling estimate is inferred.
"""

from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations, product
from pathlib import Path
from random import Random
import re
import unittest


ROOT = Path(__file__).resolve().parent
PINS = {
    "window": "143292b31c0dcf22f2c15ca0c69f3e392a8d90aa",
    "moments": "ca5ca3d599f92fbbe5b6d59509c4f6e8c83b3940",
    "rank": "76b427dfbee7982027d47cee8a6b7d04c1da9512",
}


def blob(path):
    data = path.read_bytes()
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def matmul(x, y):
    return tuple(tuple(sum(a*b for a, b in zip(row, col, strict=True))
                       for col in zip(*y, strict=True)) for row in x)


def sub(x, y):
    return tuple(tuple(a-b for a, b in zip(u, v, strict=True))
                 for u, v in zip(x, y, strict=True))


def axes(i):
    return tuple(int(j == i) for j in range(4))


def shift(x, i):
    return tuple(t+d for t, d in zip(x, axes(i), strict=True))


def minor(u, v):
    return u[0]*v[1]-u[1]*v[0]


class Contacts(unittest.TestCase):
    def test_pins(self):
        count = 0
        for stem, expected in PINS.items():
            path = ROOT / ("overlap_gluino_" + stem + "_dec27.md")
            self.assertEqual(blob(path), expected)
            links = re.findall(r"\]\((overlap_[\w]+\.md)\)\s+\*\*([0-9a-f]{40})\*\*",
                               path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(links), 12)
            for file, pin in links:
                self.assertEqual(blob(ROOT / file), pin, file)
                count += 1
        self.assertEqual(count, 43)

    def test_mixed_pair(self):
        # A nonorthogonal graph G over the first coordinate and a
        # rectangular contraction with the same range and restriction.
        one = ((1, 0), (0, 1))
        for a, b in product(range(-6, 7), repeat=2):
            v = ((1,), (a,))
            p = matmul(v, ((Q(1, 1+a*a), Q(a, 1+a*a)),))
            graph = matmul(v, ((1, 0),))
            cut = matmul(v, ((1-a*b, b),))
            for g in (graph, cut):
                self.assertEqual(matmul(p, g), g)
                self.assertEqual(matmul(g, p), p)
                self.assertEqual(matmul(sub(one, g), sub(one, p)), sub(one, g))
                self.assertEqual(matmul(matmul(p, g), sub(one, p)), sub(g, p))
                self.assertNotEqual(g, sub(g, p))
            self.assertEqual(sub(graph, cut), sub(sub(graph, p), sub(cut, p)))

    def test_plaquettes(self):
        rng = Random(305)
        sites = tuple(product(range(3), repeat=4))
        links = {(x, i): rng.randrange(-1000, 1001)
                 for x in product(range(4), repeat=4) for i in range(4)}

        def curl(x, i, j):
            return links[x, i]+links[shift(x, i), j]-links[shift(x, j), i]-links[x, j]

        def forward(x, i, j, k):
            return curl(shift(x, i), j, k)-curl(x, j, k)

        for x in sites:
            for i, j, k in combinations(range(4), 3):
                self.assertEqual(forward(x, i, j, k)-forward(x, j, i, k)
                                 + forward(x, k, i, j), 0)
        # On arbitrary affine plane data each relation sees exactly
        # three independent coefficients. No half-plaquette constant survives.
        triples = list(combinations(range(4), 3))
        for n, (i, j, k) in enumerate(triples):
            for l, (u, v) in product(range(4), combinations(range(4), 2)):
                def value(d, r, s):
                    def affine(x):
                        return int((r, s) == (u, v)) * (
                            x[l]+Q(axes(r)[l]+axes(s)[l], 2)+7)
                    return affine(axes(d))-affine((0, 0, 0, 0))
                x = value(i, j, k)-value(j, i, k)+value(k, i, j)
                self.assertEqual(abs(x), int(sorted((l, u, v)) == list(triples[n])))

    def test_holding_one_line_fixed(self):
        # On a periodic one-dimensional slice shift the actual root in
        # each term. No smoothness of the fixed sequence is required.
        rng = Random(948)
        for n in (5, 9, 17):
            f, u, k = [[rng.randrange(-50, 51) for _ in range(n)] for _ in range(3)]
            for d, i, j in product(range(-3, 4), repeat=3):
                a = sum(f[(x+d) % n]*u[(x+j) % n]*k[(x+i) % n] for x in range(n))
                b = sum(f[(x+d-j) % n]*u[x]*k[(x+i-j) % n] for x in range(n))
                c = sum(f[(x+d-i) % n]*u[(x+j-i) % n]*k[x] for x in range(n))
                self.assertEqual((a, a), (b, c))
        # Descendant, curvature and spin first moments. The divergence
        # of the product and the profile contribution cancel in both charts.
        for d, i, j, expected in ((0, 0, 1, (-1, -1, 0, 1)),
                                  (0, 1, 1, (-1, 0, -1, 0)),
                                  (1, 1, 1, (0, 0, 0, 0))):
            self.assertEqual((d-j, i-j, d-i, j-i), expected)

    def test_two_dualities(self):
        # Per color at unit time separation with the factor 1/pi^2 removed.
        def h(i, j):
            return -2*int(i == j)+8*int(i == j == 3)

        def corr(ij, kl):
            i, j = ij
            k, l = kl
            return (-h(i, k)*(j == l)+h(i, l)*(j == k)
                    + h(j, k)*(i == l)-h(j, l)*(i == k))

        pairs = (((0, 1), (2, 3)), ((0, 2), (3, 1)), ((0, 3), (1, 2)))
        for sign in (-1, 1):
            def line(i, j):
                return sum(a*b*corr(p, q) for p, a in zip(pairs[i], (1, sign))
                           for q, b in zip(pairs[j], (1, -sign)))
            for i, j in product(range(3), repeat=2):
                self.assertEqual(line(i, j), 8*(1 if i < 2 else -1)*int(i == j))
            for i in range(3):
                val = 2*3*2*(line(i, 0)*line(0, 0)-line(i, 1)*line(0, 1))
                self.assertEqual(val, 768*int(i == 0))

    def test_response_and_ratios(self):
        rng = Random(431)
        for _ in range(1024):
            def nonzero():
                return Q(rng.choice((-1, 1))*rng.randrange(1, 1000),
                         rng.randrange(1, 1000))

            d, z, q, ar4, pure, gauge, j1, j2 = [nonzero() for _ in range(8)]
            self.assertEqual(minor((-d, 0), (d, -d)), d*d)
            e1 = pure, 0
            e2 = j1, gauge
            current = tuple(z*(q*y-x) for x, y in zip(e1, e2))
            coeffs = [(nonzero(), nonzero()), (j2, 0), (0, 0), (-z/ar4, z*q/ar4)]
            for a, b in coeffs:
                law = tuple(ar4*(a*x+b*y) for x, y in zip(e1, e2))
                la = ar4*b/(z*q)
                self.assertEqual(law[1]/current[1], la)
                self.assertEqual((law[0]-la*current[0])/(pure*ar4*j2), (a+b/q)/j2)
                self.assertEqual((la == 0 and a+b/q == 0), (a == 0 and b == 0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
