"""Exact finite checks for higher energy, projection and action. No continuum inference."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha1
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import re
import unittest


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


@cache
def partitions(mask):
    """Set partitions in order of first occurrence of the external labels."""
    if not mask:
        return ((),)
    head = mask & -mask
    out = []
    for tail in partitions(mask ^ head):
        out.append((head,) + tail)
        for i, block in enumerate(tail):
            out.append((head | block,) + tail[:i] + tail[i + 1:])
    return tuple(out)


@cache
def shuffle(blocks, odd):
    crossings = 0
    used = 0
    for block in blocks:
        assert not used & block
        left = block & odd
        while left:
            bit = left & -left
            crossings += (used & odd & -bit).bit_count()
            left ^= bit
        used |= block
    return (-1) ** crossings


def forest(odd, depth, choices, wrong=False):
    """Two cells, each with the labels (shell, input, spectator).

    A direct cell chooses one center or minus its comparison field.
    Regrouped cells either bring the whole block to the first mixed
    coefficient or exclude every pure-pair coefficient. Terminal
    observation is a product over an unrestricted set partition.
    """
    pairs = (3, 24)
    centers = (0, 1, 2)

    @cache
    def cost(level, mask, how):
        for cell, pair in enumerate(pairs):
            choice = how[cell]
            part = mask & pair
            if choice in ("block", "field"):
                if part and part != pair:
                    return 0
                if part == mask == pair and choice == "block":
                    return sum(cost(level, mask, how[:cell] + (x,) + how[cell + 1:])
                               for x in (*centers, "field"))
            if isinstance(choice, tuple) and mask == pair:
                return 0
        if level == depth:
            if mask in pairs:
                j = pairs.index(mask)
                return -(11 + j) if how[j] == "field" else 0
            if mask.bit_count() != 1:
                return 0
            j, slot = divmod(mask.bit_length() - 1, 3)
            if slot == 2:
                return 7 - j
            choice = how[j]
            x = choice[slot] if isinstance(choice, tuple) else choice
            return (2 + j + 3 * x, 4 - j - x * x)[slot]
        return sum(weight(level, parts) * prod(cost(level + 1, a, how) for a in parts)
                   for parts in partitions(mask))

    @cache
    def weight(level, parts):
        # Label-dependent integral multipliers on multi-input mergers.
        return shuffle(parts, odd) * (1 + (level + sum((i + 2) * b
                                           for i, b in enumerate(parts))) % 7)

    options = (*centers, "field")
    if choices:
        options = ("block",) + (tuple(product(centers, repeat=2)) if wrong else
                                tuple((x, x) for x in centers))
    return sum(shuffle(parts, odd) * prod(cost(0, a, how) for a in parts)
               for how in product(options, repeat=2) for parts in partitions(63))


class Higher(unittest.TestCase):
    def test_pins(self):
        here = Path(__file__)
        for label, count in (("energy", 14), ("projection", 11), ("action", 15)):
            note = here.with_name("overlap_higher_" + label + "_dec26.md")
            pins = re.findall(r"\]\(([\w.-]+\.md)\)\s+\*\*([a-f0-9]{40})\*\*", note.read_text())
            self.assertEqual(len(set(pins)), count)
            for name, expected in pins:
                data = here.with_name(name).read_bytes()
                self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(),
                                 expected, name)

    def test_cell_prices(self):
        self.assertEqual(2 * (109 - 200) + 10, -172)
        self.assertEqual(109 + 4 * 5, 129)
        for q, k, m in product(range(25), (1, 3, 9, 13), range(2, 13)):
            stop = 2 * q + k
            for j in range(q, stop):
                self.assertLess(4 * (j - q) - 5 * stop, 0)
                self.assertLessEqual(109 * j - 200 * stop, -91 * stop)
                # Use log_L B = b and the limiting choice A = b + 5.
                for b in (1, 8, 23):
                    self.assertLessEqual(b * (stop - j) - (b + 5) * stop, -5 * stop)
            for j in range(stop, stop + 11):
                self.assertGreaterEqual(19 * j - 20 * q, 9 * j + 10 * k)
                self.assertLessEqual(2 * m * (j + 1 - stop),
                                     (m - 1) * 4 * (j - stop + 1))
        for p in range(1, 36):
            self.assertEqual((16 * p + 7) - 6 - 16 * p, 1)
        # Test the eighth distributional derivative on t^n (1-t)^9 on [0,1].
        # Endpoint t=1 has zero data through order eight.
        for n in range(12):
            value = sum((-1) ** j * comb(9, j) * F(factorial(n + j),
                        factorial(n + j - 8) * factorial(7) * (n + j))
                        for j in range(10) if n + j >= 8)
            self.assertEqual(value, int(n == 0))
        self.assertEqual(7 - 8 - 3, -4)

    def test_projected_quarter_turn(self):
        # Real symmetric K-exponent B. Both old tests are needed.
        def B(v):
            a, b, c = v
            return (2 * a + b, a + 3 * b, F(5, 7) * c)

        for x in product(range(-2, 3), repeat=3):
            for y in ((1, 3, -5), (0, 1, 1), (2, -1, 0)):
                self.assertEqual(dot(B(x), y), dot(x, B(y)))
                if any(x):
                    self.assertGreater(dot(x, B(x)), 0)
                    self.assertNotEqual(dot(B(x), y), dot(x, [u + v for u, v in
                                                              zip(B(y), x, strict=True)]))
        # A projected pair can agree while the two unprojected norms differ.
        self.assertNotEqual(dot((1, 1, 1), (1, 1, 1)), dot(B((1, 1, 1)), B((1, 1, 1))))

    def test_angular_cancellation(self):
        # Each real Fourier mode cos(n theta) at the four axis endpoints.
        for n in range(19):
            axis = [((1, 0, -1, 0)[n * j % 4]) for j in range(4)]
            odd = F(axis[0] - axis[2], 2)
            m0, m1 = F(axis[0] + axis[2], 2), F(axis[1] + axis[3], 2)
            if n < 3:
                self.assertEqual(-n * n * odd, -odd)
            if n < 4:
                self.assertEqual(-n * n * m0, -2 * (m0 - m1))
                self.assertEqual(-n * n * (m0 + m1), 0)
        self.assertNotEqual(-3 ** 2 * (1 - (-1) ** 3), -(1 - (-1) ** 3))
        self.assertEqual((-3) * (-4) + 3 * (-3) - 3, 0)
        self.assertEqual(2 * (-3) - 1 + 3, -4)
        self.assertEqual(-F(5, 2) - F(3, 2) + 4 - 1, -1)
        self.assertEqual(-F(5, 2) - F(3, 2) + 3 - 1, -2)

    def test_action_exponents(self):
        for w, target in zip((300, 350, 400, 450),
                             ((40, -49, 35, 25, -18, 43),
                              (80, 1, 75, 60, 32, 28),
                              (130, 51, 125, 110, 82, 28),
                              (170, 101, 165, 150, 132, 18)), strict=True):
            top = w + 50
            lowest = 350 if top % 100 else 300
            gain = lowest + 90 * (1 + (top - lowest) // 100) - 400
            lift = top - 400 + 1
            price = (350 - 400 + 1 + 100 + 10) + (w - 400 + 1 + 20)
            eta = gain - 5
            zeta = target[3]
            self.assertEqual((gain, lift, eta, zeta, price, zeta - price), target)
            self.assertLess(lift, eta)
            self.assertLess(eta, 2 * 290 - 400)
            self.assertLess(zeta, eta)
            self.assertGreaterEqual(290 - 200 - F(zeta, 2), 15)
            self.assertGreaterEqual(zeta - price, 18)
            for q, stop in product(range(25), range(7)):
                if stop > q:
                    continue
                def power(s, kind):
                    low, high = max(q - max(s, stop), 0), max(0, s - q)
                    block = -price * q + zeta * low
                    return (block - 200 * high, F(block, 2) + 200 * low - 200 * high,
                            -200 * max(s, stop))[kind]
                for j in range(q + 4):
                    for kind in range(3):
                        self.assertLessEqual(power(j, kind) - power(j + 1, kind), 300)
                # Prices include the single common-center sum.
                self.assertEqual(400 * q - 2 * power(0, 1), 400 * stop - power(0, 0))
        self.assertEqual((6 * 4) * (1 + 4) + 196, 316)
        self.assertEqual(6 * (1 + 4 + 10) + 85 * (1 + 4) + 460, 975)

    def test_ordered_lifts(self):
        # c_s = L^4 M_s c_{s+1} + z_s, with varying triangular, noncommuting matrices.
        def lower(j, v):
            x, y = v
            return (3 * x + (j + 1) * y, F(j + 1, j + 2) * y)

        def lift(j, v):
            x, y = v
            b = F(j + 2, j + 1) * y
            return (F(x - (j + 1) * b, 3), b)

        for q in range(1, 14):
            z = [(2 - i, 2 * i - 1) for i in range(q + 1)]
            c = [None] * q + [z[q]]
            for s in reversed(range(q)):
                c[s] = tuple(x + y for x, y in zip(lower(s, c[s + 1]), z[s], strict=True))
            v = tuple(F(x, 5 ** 4) for x in c[0])
            y = tuple(5 ** 4 * x for x in v)
            for s in range(q + 1):
                err = [0, 0]
                for t in range(s):
                    row = z[t]
                    for i in range(t, s):
                        row = lift(i, row)
                    for j in (0, 1):
                        err[j] -= row[j]
                self.assertEqual([c[s][j] - y[j] for j in (0, 1)], err)
                y = lift(s, y)
        self.assertNotEqual(lift(1, lift(0, (1, 1))), lift(0, lift(1, (1, 1))))

    def test_first_reunion(self):
        self.assertEqual(len(partitions(63)), 203)
        for parity in (9, 15, 29, 43, 55, 63):
            for depth in (1, 3):
                direct = forest(parity, depth, False)
                self.assertEqual(forest(parity, depth, True), direct)
                if depth == 1:
                    self.assertNotEqual(forest(parity, depth, True, wrong=True), direct)
        # Two additional odd external variables change the source-order sign
        # and the i-power separately. Their combined factor stays the same.
        for b in range(20):
            self.assertEqual((b + 2 + 2 * comb(b + 2, 2)) % 4,
                             (b + 2 * comb(b, 2)) % 4)

    def test_heat_sandwich(self):
        # A graded 4-state example with one odd charge preserving energies.
        H = (1, 1, 2, 2)
        Q = ((0, 2, 0, 0), (0, 0, 0, 0), (0, 0, 0, 3), (0, 0, 0, 0))
        pairs = list(product(range(4), repeat=2))

        def derivative(op):
            return {(i, j): (H[j] - H[i]) * op[i, j] for i, j in pairs}

        def act(op, b):
            return {(i, j): sum(Q[i][k] * op[k, j] - (-1) ** b * op[i, k] * Q[k][j]
                                for k in range(4)) for i, j in pairs}

        for b in (0, 1):
            field = {(i, j): (2 + i + 3 * j) * ((i + j) % 2 == b) for i, j in pairs}
            delta = act(field, b)
            self.assertTrue(any(delta.values()))
            self.assertEqual(derivative(delta), act(derivative(field), b))
            self.assertFalse(any(act(delta, 1 - b).values()))
            for left, right in ((F(1, 2), F(1, 3)), (F(1), F(1)), (F(4, 5), F(2, 7))):
                def sandwich(op):
                    return {(i, j): left ** H[i] * right ** H[j] * op[i, j] for i, j in pairs}
                self.assertEqual(act(sandwich(field), b), sandwich(delta))


if __name__ == "__main__":
    unittest.main(verbosity=2)
