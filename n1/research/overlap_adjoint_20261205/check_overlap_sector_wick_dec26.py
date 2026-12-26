"""Exact finite tests for overlap_sector_wick_dec26.md. No continuum input is computed."""

from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import re
import unittest


def transpose(a):
    return list(map(list, zip(*a, strict=True)))


def diag(*v):
    return [[Q(x if i == j else 0) for j in range(len(v))] for i, x in enumerate(v)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def multiply(a, *rest):
    for b in rest:
        cols = transpose(b)
        a = [[sum(x * y for x, y in zip(row, col, strict=True)) for col in cols] for row in a]
    return a


def inverse(a):
    n = len(a)
    eye = diag(*([1] * n))
    t = [u + v for u, v in zip(a, eye, strict=True)]
    for i in range(n):
        pivot = next((j for j in range(i, n) if t[j][i]), None)
        if pivot is None:
            raise ValueError("singular pair data")
        t[pivot], t[i] = t[i], t[pivot]
        t[i] = [Q(x, t[i][i]) for x in t[i]]
        for j in range(n):
            if i != j:
                t[j] = [x - t[j][i] * y for x, y in zip(t[j], t[i], strict=True)]
    return [row[n:] for row in t]


def sign(p):
    return (-1) ** sum(x > y for x, y in combinations(p, 2))


def det(a):
    # Leibniz formula, independent of the elimination used for inverses.
    z = 0
    for p in permutations(range(len(a))):
        t = sign(p)
        for i, j in enumerate(p):
            t *= a[i][j]
            if not t:
                break
        z += t
    return z


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def wick_invariant(a):
    return tr(a) ** 3 - det(a) * tr(inverse(a)) ** 3


def frame(rng, n):
    # A product of integral shears, signs, permutations and rational dilations.
    a = diag(*(Q(rng.choice([-3, -2, 1, 4]), rng.randint(1, 5)) for _ in range(n)))
    for _ in range(3 * n):
        i, j = rng.sample(range(n), 2)
        k = rng.choice([-2, -1, 1, 2])
        a[i] = [x + k * y for x, y in zip(a[i], a[j], strict=True)]
    rng.shuffle(a)
    return a


PAIRS = list(combinations(range(4), 2))


def wedge(s):
    return [[s[i][k] * s[j][l] - s[i][l] * s[j][k]
             for k, l in PAIRS] for i, j in PAIRS]


def wick(s):
    # Retain the two one-site contractions until the connected subtraction.
    # Each Wick term comes from a separate crossing parity of the four letters.
    def value(i, j, k, l):
        total = 0
        for u, v in product(range(3), repeat=2):
            indices = [i, j, k, l]
            colors = [u, u, v, v]

            def pair(a, b):
                if colors[a] != colors[b]:
                    return 0
                if a < 2 <= b:
                    return s[indices[a]][indices[b]]
                return (colors[a] + 1) * (indices[b] - indices[a]) * (a // 2 + 1)

            for mate in (1, 2, 3):
                m, n = (h for h in (1, 2, 3) if h != mate)
                total += (-1) ** (mate - 1) * pair(0, mate) * pair(m, n)
        return total - 6 * (j - i) * 12 * (l - k)
    return [[value(*p, *q) for q in PAIRS] for p in PAIRS]


def two(short, long, ratio):
    return scale(ratio**6, multiply(short, inverse(long)))


def four(ss, ls, sl, ll, ratio):
    return scale(ratio**12, multiply(ss, inverse(ls), sl, inverse(ll)))


class SectorWick(unittest.TestCase):
    def test_sources(self):
        note = Path(__file__).with_name("overlap_sector_wick_dec26.md")
        body = note.read_text(encoding="utf-8")
        pins = re.findall(r"\((overlap_\w+\.md)\),?\s*(?:blob )?\*\*([a-f0-9]{40})\*\*", body)
        self.assertEqual(len({name for name, _ in pins}), 10)
        for name, expected in pins:
            data = note.with_name(name).read_bytes()
            header = ("blob %d\0" % len(data)).encode()
            self.assertEqual(sha1(header + data).hexdigest(), expected, name)
        self.assertIn("69d8e6889e919100388ba39dbf2999be4b83be92", body)

    def test_crossings_colors_and_exterior_form(self):
        rng = Random(30526)
        metric = [[sign(p + q) if len(set(p + q)) == 4 else 0 for q in PAIRS] for p in PAIRS]
        self.assertEqual(multiply(metric, metric), diag(*([1] * 6)))
        for _ in range(12):
            s = frame(rng, 4)
            t = frame(rng, 4)
            m = wedge(s)
            self.assertEqual(wick(s), scale(-3, m))
            self.assertEqual(wedge(multiply(s, t)), multiply(m, wedge(t)))
            self.assertEqual(multiply(transpose(m), metric, m), scale(det(s), metric))
            self.assertEqual(det(m), det(s) ** 3)
            self.assertEqual(wick_invariant(m), 0)
            self.assertNotEqual(wick(s), scale(3, m))

    def test_arbitrary_local_bases(self):
        rng = Random(120526)
        rejected = 0
        for _ in range(8):
            s, t, u, v = [frame(rng, 4) for _ in range(4)]
            x, y, z, w = [frame(rng, 6) for _ in range(4)]
            a = multiply(x, wick(s), transpose(y))
            b = multiply(z, wick(t), transpose(y))
            c = multiply(z, wick(u), transpose(w))
            d = multiply(x, wick(v), transpose(w))
            ratio = Q(2, 9)
            observed = four(a, b, c, d, ratio)
            expected = multiply(x, wedge(multiply(s, inverse(t), u, inverse(v))), inverse(x))
            self.assertEqual(observed, scale(ratio**12, expected))
            self.assertEqual(wick_invariant(observed), 0)
            other = multiply(x, wick(t), transpose(y))
            self.assertEqual(wick_invariant(two(a, other, ratio)), 0)
            # A column basis chosen inconsistently at one end must be detectable.
            bad = multiply(c, diag(1, 1, 1, 1, 1, 2))
            rejected += wick_invariant(four(a, b, bad, d, ratio)) != 0
        self.assertEqual(rejected, 8)

    def test_logarithms_and_transposes(self):
        rng = Random(1212)
        for ratio in [Q(1, 2), Q(1, 3), Q(5, 11), Q(1)]:
            gram = diag(1, 1, -7, -7, -7, 7)
            gram[0], gram[1] = gram[1], gram[0]
            gram[0][1] = gram[1][0] = Q(13, 5)
            dr = diag(2, 2, 1, 1, 1, 1)
            ds = diag(2 / ratio, 2 / ratio, 1, 1, 1, 1)
            z = frame(rng, 6)

            def model(d, r):
                g = multiply(z, inverse(d))
                return scale(r**-6, multiply(g, gram, transpose(g)))

            r, s = Q(1, 7), Q(1, 175)
            a, b = model(ds, s), model(dr, r)
            for matrix, power in ((two(a, b, s / r), 2),
                                  (four(a, transpose(b), transpose(a), b, s / r), 4)):
                t = ratio**power
                expected = 8 * (t - 1)**3 * (t + 1) / t
                self.assertEqual(wick_invariant(matrix), expected)
                if ratio == Q(1, 2):
                    self.assertEqual(expected, Q(-135, 8) if power == 2 else Q(-57375, 512))
                self.assertEqual(expected == 0, ratio == 1)
        with self.assertRaises(ValueError):
            wick_invariant(diag(1, 1, 0, 1, 1, 1))

    def test_why_one_cannot_average_the_minor(self):
        s = diag(1, 1, 1, 1)
        t = diag(2, 3, 5, 7)
        average = [[(x + y) / 2 for x, y in zip(i, j, strict=True)]
                   for i, j in zip(wedge(s), wedge(t), strict=True)]
        self.assertEqual(wick_invariant(wedge(t)), 0)
        self.assertNotEqual(wick_invariant(average), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
