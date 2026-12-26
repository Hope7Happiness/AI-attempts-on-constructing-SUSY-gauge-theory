"""Exact finite checks of signs, powers and source pins. No cutoff or volume theorem."""

from fractions import Fraction as F
from hashlib import sha1
from itertools import permutations, product
from pathlib import Path
import re
import unittest


# Each operator sends a bit string to a sparse column. Use exact rational amplitudes.
def combine(*terms):
    def column(mask):
        out = {}
        for coefficient, op in terms:
            for k, v in op(mask).items():
                out[k] = out.get(k, 0) + coefficient * v
        return {k: v for k, v in out.items() if v}
    return column


def word(*operators):
    def column(mask):
        vec = {mask: 1}
        for op in reversed(operators):
            out = {}
            for entry, amplitude in vec.items():
                for k, v in op(entry).items():
                    out[k] = out.get(k, 0) + amplitude * v
            vec = {k: v for k, v in out.items() if v}
        return vec
    return column


def bracket(x, y, odd=True):
    return combine((1, word(x, y)), (1 if odd else -1, word(y, x)))


def fermion(i, create):
    bit = 1 << i

    def column(mask):
        if bool(mask & bit) == create:
            return {}
        return {mask ^ bit: (-1) ** (mask & (bit - 1)).bit_count()}
    return column


c = [fermion(i, False) for i in range(6)]
adj = [fermion(i, True) for i in range(6)]
number = [word(b, a) for a, b in zip(c, adj, strict=True)]
identity = word()
q = combine((1, word(c[0], number[1])), (1, word(c[2], number[3])))
qstar = combine((1, word(adj[0], number[1])), (1, word(adj[2], number[3])))
energy = combine((1, number[1]), (1, number[3]))


class Charges(unittest.TestCase):
    def test_source_objects(self):
        here = Path(__file__)
        for label, count in (("boundary", 8), ("flux", 7), ("products", 9), ("frames", 12)):
            body = here.with_name("overlap_sector_" + label + "_dec26.md").read_text()
            pins = re.findall(r"\]\(([\w.-]+\.md)\)\s+\*\*([a-f0-9]{40})\*\*", body)
            self.assertEqual(len(set(pins)), count, label)
            for name, expected in pins:
                data = here.with_name(name).read_bytes()
                obj = b"blob %d\0" % len(data) + data
                self.assertEqual(sha1(obj).hexdigest(), expected, name)

    def test_exterior_forms_on_local_vectors(self):
        # Exterior detector is even or odd. Its nontrivial entries remain visible
        # on states translated to the detector. Compression to local states is scalar.
        even = combine((3, identity), (5, number[4]), (-7, word(adj[4], adj[5])))
        odd = combine((2, adj[4]), (3, c[5]))
        for probe, parity in ((even, 0), (odd, 1)):
            for i in range(4):
                for mask in range(64):
                    self.assertFalse(bracket(probe, adj[i], bool(parity))(mask))
                    self.assertFalse(bracket(probe, c[i], bool(parity))(mask))
            reading = probe(0).get(0, 0)
            for i, j in product(range(16), repeat=2):
                self.assertEqual(probe(j).get(i, 0), reading * (i == j))
        self.assertNotEqual(even(16)[16], even(0)[0])
        self.assertNotEqual(odd(0).get(16), 0)
        # Positive trace weights with spectral graph order k = 1/2.
        states = [(0, F(1, 7)), (2, F(2, 7)), (10, F(4, 7))]
        weighted = sum(p * (1 + energy(j).get(j, 0)) for j, p in states)
        self.assertEqual(weighted, F(17, 7))

    def test_real_squares_and_adjoints(self):
        first = combine((1, q), (1, qstar))
        second_without_i = combine((1, q), (-1, qstar))
        for i in range(64):
            for j in range(64):
                self.assertEqual(q(i).get(j, 0), qstar(j).get(i, 0))
            self.assertFalse(word(q, q)(i))
            self.assertFalse(word(qstar, qstar)(i))
            self.assertEqual(word(first, first)(i), energy(i))
            self.assertEqual(word(second_without_i, second_without_i)(i),
                             {k: -v for k, v in energy(i).items()})
            self.assertEqual(bracket(q, qstar)(i), energy(i))
            self.assertFalse(bracket(first, second_without_i)(i))
        self.assertFalse(q(0))
        self.assertFalse(qstar(0))

    def test_nested_bracket_and_jacobi(self):
        # Nonzero boundary vector: q acts on the triple creation at 2,3,4.
        inner = combine((1, qstar), (F(3, 7), word(adj[2], adj[3], adj[4])), (8, c[4]))
        outer = combine((1, q), (-31, adj[5]), (11, c[5]))
        pair = bracket(outer, inner)
        global_pair = bracket(q, qstar)
        error = combine((1, pair), (-1, global_pair))
        self.assertTrue(error(0))
        for mask in range(64):
            self.assertEqual(pair(mask), bracket(q, inner)(mask))
        for a, parity in ((adj[1], 1), (adj[0], 1), (word(adj[0], adj[1]), 0), (identity, 0)):
            lhs = word(error, a)(0)
            rhs = word(a, q, inner)(0)
            self.assertTrue(rhs)
            self.assertEqual(lhs, rhs)
            self.assertEqual(bracket(inner, a, parity)(0), bracket(qstar, a, parity)(0))
            if parity:
                self.assertNotEqual(lhs, {k: -v for k, v in rhs.items()})
        self.assertNotEqual(bracket(outer, inner, False)(0), pair(0))

    def test_ordered_replacements_and_bad_diagonal(self):
        # A large annihilation coefficient is harmless for mutually separated
        # errors. Reusing the same mode exposes the otherwise hidden diagonal.
        # Use a global charge supported only in the inner modes for this test.
        base = [word(op, number[1]) for op in (c[0], adj[0], c[0])]
        localized = [combine((1, t), (F(1, 2**(i+2)), adj[i+3]), (2**(3*i+7), c[i+3]))
                     for i, t in enumerate(base)]
        for order in permutations(range(3)):
            for a, parity in ((adj[1], 1), (word(adj[0], adj[1]), 0)):
                current = localized.copy()
                start = word(*(current[i] for i in order), a)(0)
                expected = word(*(base[i] for i in order), a)(0)
                self.assertNotEqual(start, expected)
                for index in (2, 1, 0):
                    pos = order.index(index)
                    left = [current[i] for i in order[:pos]]
                    right = [current[i] for i in order[pos + 1:]] + [a]
                    correction = combine((1, current[index]), (-1, base[index]))
                    direct = word(*left, correction, *right)(0)
                    moved = word(*left, *right, current[index])(0)
                    sign = (-1) ** (len(right) - 1 + parity)
                    self.assertEqual(direct, {k: sign * v for k, v in moved.items()})
                    current[index] = base[index]
                self.assertEqual(word(*(current[i] for i in order), a)(0), expected)
        for r in (3, 5, 11, 19):
            op = combine((1, base[0]), (F(1, r*r), adj[4]), (r**4, c[4]))
            self.assertEqual(word(op, op)(0), {0: r*r})
            self.assertFalse(word(base[0], base[0])(0))

    def test_fourier_constants_and_cross_terms(self):
        # Remove pi factors before doing the rational arithmetic.
        density = F(2, 8) * F(4, 3)
        self.assertEqual(density, F(1, 3))
        self.assertEqual(density * F(4, 3), F(4, 9))
        for n in range(1, 65):
            # Sum the full ordered table, independently of the lag bound.
            row = sum(F(1, 8**abs(i-j)) for i, j in product(range(n), repeat=2))
            self.assertLessEqual(row / n**2, F(9, 7*n))
            self.assertEqual(row, F(9*n, 7) - F(16, 49)*(1-F(1, 8**n)))
        for i, j in product(range(12), repeat=2):
            x, y = sorted([2**i, 2**j])
            self.assertEqual(F((x*y)**3, y**5 * y), F(x, y)**3)
        self.assertGreater(F((32*32)**3, 32**5), F(9, 7))

    def test_support_and_exponents(self):
        for n in range(9, 2000):
            # sqrt((n+1)/n) < 3/2, and 2/5 > 3/10.
            self.assertLess(4*(n+1), 9*n)
            self.assertGreater(F(2, 5), 3*F(1, 10))
        for p in range(2, 20):
            self.assertLessEqual(6-5*p, 1-2*p)
        # b^3 exp(-b/2) <= 4! 2^4 / b by the fourth exponential term.
        for b in (10, 40, 800, 10000):
            self.assertEqual(F(b**3, 1) / (F(b, 2)**4 / 24), F(384, b))
        for s in (0, 1, 2):
            for n in (0, 1, 7, 23):
                ratio = F(1, 2**(5-2*s))
                mass = F(31, 32) * ratio**n / (1-ratio)
                self.assertLessEqual(mass, 2**(2*s) * ratio**n / (1-ratio))
        self.assertEqual(5-2*F(5, 2), 0)  # Endpoint geometric sum fails.


if __name__ == "__main__":
    unittest.main(verbosity=2)
