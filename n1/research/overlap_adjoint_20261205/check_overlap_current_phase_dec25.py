"""Exact finite checks for overlap_current_phase_dec25.md, using only the standard library."""

from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import re
import unittest


def tr(a):
    return [list(row) for row in zip(*a, strict=True)]


def unit(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def mul(a, *more):
    for b in more:
        assert len(a[0]) == len(b)
        columns = tr(b)
        a = [[sum(x * y for x, y in zip(r, c, strict=True)) for c in columns] for r in a]
    return a


def add(a, b, sign=1):
    return [[x + sign * y for x, y in zip(r, s, strict=True)] for r, s in zip(a, b, strict=True)]


def inverse(a):
    n = len(a)
    x = [r + s for r, s in zip(a, unit(n), strict=True)]
    for i in range(n):
        j = next(j for j in range(i, n) if x[j][i])
        x[i], x[j] = x[j], x[i]
        x[i] = [Q(t) / x[i][i] for t in x[i]]
        for j in range(n):
            if j != i:
                x[j] = [t - x[j][i] * u for t, u in zip(x[j], x[i], strict=True)]
    out = [r[n:] for r in x]
    assert mul(a, out) == unit(n)
    return out


def projector(u):
    return mul(u, inverse(mul(tr(u), u)), tr(u))


def graph(x):
    u = unit(len(x)) + x
    return u, projector(u), mul(u, unit(2 * len(x))[:len(x)])


def compressed(a, indices):
    return [[a[i][j] for j in indices] for i in indices]


# Each row of a monomial matrix has one column and an exponent of i, modulo four.
def compose(a, b):
    return tuple((b[j][0], (e + b[j][1]) % 4) for j, e in a)


def conj(a):
    return tuple((j, -e % 4) for j, e in a)


def neg(a):
    return tuple((j, (e + 2) % 4) for j, e in a)


class CurrentPhase(unittest.TestCase):
    def test_graph_and_complementary_ends(self):
        # Two fine aliases and one coarse mode. A real scalar calculation can
        # be doubled on each paired spin. Use nonsymmetric X as well.
        trials = 0
        for a, b, c in product(range(1, 4), range(-2, 3), (1, 2)):
            s = [[Q(a, 5), Q(c, 4)]]
            x = [[Q(2, 3), Q(b, 3)], [Q(c, 7), Q(a, 2)]]
            xp = mul(s, x, tr(s))
            u, p, raw = graph(x)
            _, h, coarse = graph(xp)
            w = [[-xp[0][0]], [Q(1)]]
            af = unit(4)[:2] + [[Q(0), Q(0)] + s[0]]
            ag = [[s[0][0], Q(0)], [s[0][1], Q(0)], [Q(0), Q(1)]]
            # Rectangular (3), in the graph coordinates rather than an orthonormal frame.
            aug = tr(tr(mul(af, u)) + tr(mul(ag, w)))
            rows = inverse(aug)
            k, t = mul(u, rows[:2]), mul(w, rows[2:])
            m = mul(k, af)
            eh, ep_t = mul(k, ag, h), mul(t, af)
            self.assertEqual(mul(p, eh), eh)
            self.assertEqual(mul(ep_t, add(unit(4), p, -1)), ep_t)
            self.assertEqual(mul(m, m), m)
            self.assertEqual(mul(p, raw, add(unit(4), p, -1)), add(raw, p, -1))
            self.assertEqual(mul(p, m, add(unit(4), p, -1)), add(m, p, -1))
            rest = mul(eh, add(coarse, h, -1), ep_t)
            self.assertEqual(raw, add(m, rest))
            self.assertEqual(add(raw, p, -1), add(add(m, p, -1), rest))
            # An unprojected expectation on the *fine* formal pair loses a term.
            self.assertNotEqual(raw, add(add(m, p, -1), rest))
            self.assertNotEqual(raw[2:], add(raw, p, -1)[2:])
            trials += 1
        self.assertEqual(trials, 30)

    def test_window_and_marginal(self):
        for n in (9, 12, 17):
            step = [[Q(int((i-j) % n in (1, n-1)), 5) for j in range(n)] for i in range(n)]
            a = add(unit(n), step, -1)
            full = inverse(a)
            window = add(add(unit(n), step), mul(step, step))
            defect = add(mul(a, window), unit(n), -1)
            self.assertEqual(add(window, full, -1), mul(full, defect))
            self.assertNotEqual(inverse(compressed(a, (0, 1))), compressed(full, (0, 1)))
            for i in range(n):
                self.assertEqual(sum(abs(z) for z in defect[i]), Q(2, 5)**3)
                self.assertEqual(sum(abs(z) for z in add(full, window, -1)[i]), Q(2, 5)**3 / Q(3, 5))
                j = (i + 3) % n
                self.assertEqual(window[i][j], 0)
                self.assertGreater(2 * full[i][j]**2, 0)  # New connected contraction of two squares.

    def test_spin_and_real_structure(self):
        identity = tuple((j, 0) for j in range(4))
        jspin = ((1, 0), (0, 2), (3, 0), (2, 2))
        gamma = (
            ((3, 3), (2, 3), (1, 1), (0, 1)),
            ((3, 2), (2, 0), (1, 0), (0, 2)),
            ((2, 3), (3, 1), (0, 1), (1, 3)),
            ((2, 0), (3, 0), (0, 0), (1, 0)),
        )
        self.assertEqual(compose(jspin, conj(jspin)), neg(identity))
        for g in gamma:
            self.assertEqual(compose(g, g), identity)
            self.assertEqual(compose(conj(g), jspin), compose(jspin, g))
        for g, h in combinations(gamma, 2):
            self.assertEqual(compose(g, h), neg(compose(h, g)))
            for v in gamma:
                s = compose(compose(g, h), v)
                self.assertEqual(compose(conj(s), neg(jspin)), compose(neg(jspin), s))
        for b in range(33):
            self.assertEqual((b + 2 * (b * (b-1) // 2)) % 4, b % 2)

    def test_line_and_phase(self):
        # Rational unit vectors with both choices of the final real sign.
        for sign, n in product((-1, 1), range(4, 100)):
            def vector(j):
                return (sign * Q(j*j - 1, j*j + 1), Q(2*j, j*j + 1))
            s, t = vector(n)
            sn, tn = vector(n+1)
            self.assertEqual(s*s + t*t, 1)
            self.assertEqual(abs(s-sign), t*t/(1+abs(s)))
            rot = [[s*sn+t*tn, t*sn-s*tn], [s*tn-t*sn, s*sn+t*tn]]
            self.assertEqual(mul(rot, [[s], [t]]), [[sn], [tn]])
            self.assertEqual(mul(tr(rot), rot), unit(2))
            self.assertLess(sum(abs(x) for x in add(rot, unit(2), -1)[0]), Q(1, 4))
            self.assertEqual(mul([[-tn, sn]], rot), [[-t, s]])
            self.assertNotEqual(s, 0)
            # The reflected transverse test has nonzero response on the second coordinate.
            self.assertEqual(mul([[-t, s]], [[s], [t]]), [[0]])
            for x in (s, sn):
                z = (Q(3, 5) * x, Q(4, 5) * x)
                self.assertEqual(sum(v*v for v in z), x*x)
                self.assertNotEqual(z, (1, 0))

    def test_cited_blobs(self):
        here = Path(__file__).parent
        note = (here / "overlap_current_phase_dec25.md").read_text()
        pins = re.findall(r"\]\((overlap_[a-z0-9_]+\.md)\),\s+blob \*\*([0-9a-f]{40})\*\*", note)
        self.assertEqual(len(pins), note.count("blob **"))
        self.assertGreaterEqual(len(pins), 10)
        for name, ref in pins:
            data = (here / name).read_bytes()
            actual = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            self.assertEqual(actual, ref, name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
