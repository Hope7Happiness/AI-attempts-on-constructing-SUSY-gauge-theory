"""Exact finite controls for the prescribed-order overlap notes, 26 December.

No finite calculation checks the analytic estimates uniformly. This program
uses Python's standard library and the proof and review files in this folder.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha1
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parent
PINS = {
    "overlap_order_common_review_dec26.md": "c9e76b194cf0d768f88e1751b0ce9ed4b55424cf",
    "overlap_order_common_dec26.md": "c52916b3d8e57018f014a0f874db2deba93bd059",
    "overlap_order_integration_dec26.md": "b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9",
    "overlap_order_integration_review_dec26.md": "1144884c8d81613afa8f03f40c8ebee16ea5b6a8",
    "overlap_order_kernels_dec26.md": "2defd13a61842e148cf526e84dd05a93ce149c19",
    "overlap_order_kernels_review_dec26.md": "bc859c5b3e9cfadd3733d77b76dc77e552ccb50e",
    "overlap_order_limits_dec26.md": "3d5c89f9b1486d69f80da15a82b4fbf4979b3406",
    "overlap_order_limits_review_dec26.md": "f264640bc9c70fbb274ff6c8d86d7db4a55c7be4",
    "overlap_order_marks_dec26.md": "8f15ec7cbb92f9f578b34d0b69d17cec24aed34b",
    "overlap_order_marks_review_dec26.md": "bf686e29d94ca9a91b7414751ab10269d6eab736",
    "overlap_order_normalization_dec26.md": "6b5b14e9c0e6589d5c0e25181db3a5b9460f3299",
    "overlap_order_normalization_review_dec26.md": "5bf7df37c80528e968c182aa0f873b22d7b1632f",
    "overlap_order_reflection_dec26.md": "9faaedec5696cb970fcdb082f1bddbe3b5ec9658",
    "overlap_order_reflection_review_dec26.md": "c3a337a56951e18a50b80ed543b32d3b00561a97",
    "overlap_order_running_dec26.md": "ba6bc61899545c7db2ba84f64bdcf0d81f561da5",
    "overlap_order_running_review_dec26.md": "94b5d093acfd44d0793e9e89bac448f94c2f8db7",
    "overlap_order_vacuum_dec26.md": "1ef67351493cd6eb3b4f2c9c4fcc570035972204",
    "overlap_order_vacuum_review_dec26.md": "1b0345c881b98b58d41b4e82223b22d4c210f3b5",
}


def blob(path):
    data = path.read_bytes()
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def convolve(a, b, spacing=1):
    out = defaultdict(int)
    for x, cx in a.items():
        for y, cy in b.items():
            out[x + spacing * y] += cx * cy
    return dict(out)


def box(width, m):
    digit = {x: 1 for x in range(-(width // 2), width // 2 + 1)}
    a = {0: 1}
    for _ in range(m):
        a = convolve(a, digit)
    return a


def signed_binomial(n, d):
    return prod(n - j for j in range(d)) // factorial(d)


def difference(terms, step=1):
    return {x: terms.get(x + step, 0) - terms.get(x, 0)
            for x in (set(terms) | {i - step for i in terms})}


def powers_of_i(k):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[k % 4]


def gaussian_derivative(poly):
    # z has mean t and variance 1+t. The log derivative of its density
    # at fixed z is y/(1+t) - 1/[2(1+t)] + y²/[2(1+t)²], y=z-t.
    # Store monomials y^j (1+t)^(-l) in the density quotient.
    out = defaultdict(F)
    for (j, l), value in poly.items():
        if j:
            out[j - 1, l] -= j * value
        out[j, l + 1] -= (l + F(1, 2)) * value
        out[j + 1, l + 1] += value
        out[j + 2, l + 2] += value / 2
    return {key: x for key, x in out.items() if x}


def moment(n):
    return 0 if n % 2 else prod(range(1, n, 2))


def derivative_of_moment(n, r):
    # Expand the n-th moment of t + sqrt(1+t) times a standard Gaussian.
    return factorial(r) * sum(comb(n, h) * moment(h) * comb(h // 2, r - n + h)
                              for h in range(0, n + 1, 2) if 0 <= r - n + h <= h // 2)


class Orders(unittest.TestCase):
    def test_proofs_and_reviews(self):
        self.assertEqual(len(PINS), 18)
        for name, digest in PINS.items():
            path = ROOT / name
            self.assertEqual(blob(path), digest, name)
            if "_review_" in name:
                proof = name.replace("_review_", "_")
                self.assertIn(PINS[proof], path.read_text(encoding="utf-8"))
                continue
            data = path.read_text(encoding="utf-8")
            self.assertIn("693327be07b624cd7c98344da10f6c6bab533fbb", data)
            pins = re.findall(r"^\* \[.*?\]\(([^)]+\.md)\)\s+\*\*([0-9a-f]{40})\*\*\.",
                              data, flags=re.M)
            self.assertTrue(pins)
            self.assertEqual(len(pins), len(re.findall(r"^\* \[", data, re.M)))
            for supplier, actual in pins:
                self.assertEqual(blob(ROOT / supplier), actual, (name, supplier))

    def test_alias_zeros_and_true_differences(self):
        # A common residue moment is equivalent to a zero at every nontrivial
        # width-th root of unity. Check sharpness at m, and the tile identity.
        for L, m in product((3, 5, 9), range(4, 13)):
            w = box(L, m)
            self.assertEqual(sum(w.values()), L**m)
            self.assertEqual(w, {-x: c for x, c in w.items()})
            self.assertEqual(convolve(w, box(3, m), L), box(3 * L, m))
            for j in range(m + 1):
                moments = [sum(c * x**j for x, c in w.items() if x % L == r)
                           for r in range(L)]
                self.assertEqual(len(set(moments)) == 1, j < m)
            dw = w
            for j in range(1, m):
                dw = difference(dw)
                self.assertLessEqual(sum(map(abs, dw.values())), 2**j * L**(m - j))
                self.assertEqual(sum(x**j * c for x, c in dw.items()),
                                 (-1)**j * factorial(j) * L**m)

    def test_newton_and_distance_split(self):
        for p in range(2, 15):
            for z in (-31, -9, -2, -1, 0, 2, 8, 15):
                for d in range(p):
                    values = {i: i**d for i in range(p)}
                    interpolated = 0
                    for j in range(p):
                        interpolated += signed_binomial(z, j) * values[0]
                        values = difference(values)
                    self.assertEqual(interpolated, z**d)
            for L in (3, 9, 27, 81):
                for r in range(0, 4 * L + 3):
                    if r <= L:
                        self.assertLessEqual(r * r, (1 + r)**p)
                    else:
                        bound = L * (1 + F(r, L))**p + L + r
                        self.assertLessEqual(L * bound, (2**p + 2) * (1 + r)**p)
                        for j in range(p):
                            self.assertLessEqual(L**(p-j) * (1+r)**j, (1+r)**p)
        # One moment would fail to pay the quadratic term at r=L.
        self.assertGreater(81**2, 4 * (1 + 81))

    def test_radial_decomposition_and_link_integration(self):
        # p has one nonzero monomial component. Compute its contraction
        # with dp and the gradient separately, including negative shifts.
        for d in range(11):
            for a in range(d + 1):
                for x, y in ((-4, 3), (-1, -2), (1, 5), (2, 1)):
                    b = d - a
                    f = x**a * y**b
                    dx = F(a * f, x)
                    dy = F(b * f, y)
                    contraction = (y * dy, -x * dy)
                    gradient = (f + x * dx, x * dy)
                    self.assertEqual(tuple((u+v)/(d+1) for u, v in zip(contraction, gradient)),
                                     (f, 0))
                    # On an x-directed edge the average operator has unit diagonal.
                    edge = sum(F(comb(a, j) * x**j, a-j+1) for j in range(a+1))
                    self.assertEqual(edge * (a+1), (x+1)**(a+1)-x**(a+1))
                    self.assertEqual(dx * x + dy * y, d * f)

    def test_held_marginal_derivatives(self):
        # The full precision [[2,-1],[-1,1]]/(1+t) has Schur complement
        # 1/(1+t) on the retained coordinate, distinct from its diagonal.
        self.assertEqual(F(2) - F(-1)**2, 1)
        poly = {(0, 0): F(1)}
        for r in range(15):
            self.assertEqual(max(j for j, _ in poly), 2*r)
            self.assertEqual(poly[2*r, 2*r], F(1, 2**r))
            for n in range(17):
                integrated = sum(value * moment(n+j) for (j, l), value in poly.items())
                self.assertEqual(integrated, derivative_of_moment(n, r), (n, r))
            poly = gaussian_derivative(poly)

    def test_contact_costs_and_radii(self):
        # Twice the dimensions are integers. The negative scalar branch
        # is reached only at integer total weight by the parity condition.
        for p in (1, 2, 4, 7, 13, 31):
            delta = F(1, 40*p)
            for twice_dim in (6, 7, 8, 9, 10, 17, 24, 47):
                excess = max(0, twice_dim-8)
                D = max(5, 4+(p*excess+1)//2)
                nu = 1-F(1, 20*(D+2))
                k_star = F(excess, 2) + 4*delta
                for n in range(1, p+1):
                    hi = 8+n*(twice_dim-8)
                    self.assertLessEqual(hi, 2*D)
                    for w in range(4-n, hi//2+1):
                        kappa = w-4+(2*n-1)*delta
                        self.assertLessEqual(kappa, n*(k_star-2*delta))
                        power = 4+kappa - (nu*(w+1) if w >= 0 else 0)
                        self.assertLessEqual(power, F(-9, 10) if w >= 0 else F(-19, 20))
                    for factors in range(2, n+1):
                        parts = [1]*(factors-1)+[n-factors+1]
                        costs = [F(h*(twice_dim-8), 2)+(2*h-1)*delta for h in parts]
                        self.assertEqual(sum(costs)+(factors-1)*delta,
                                         F(hi, 2)-4+(2*n-1)*delta)
                    for groups in range(2, 22):
                        self.assertLessEqual(k_star*n*groups, 2*k_star*p*(groups-1))
                    self.assertEqual((D+5)*n+2 - (D+1)*n, 4*n+2)
        self.assertEqual(F(4)-4*F(9, 10)-F(4, 5)-F(1, 25), F(-11, 25))
        self.assertEqual(F(-9, 10)+F(1, 20), F(-17, 20))

    def test_anchor_combinatorics_and_inversion(self):
        # Enumerate ordered rooted trees by their first subtree split.
        trees = [1]
        for q in range(1, 28):
            trees.append(sum(trees[j]*trees[q-1-j] for j in range(q)))
            self.assertEqual(trees[q]*(q+1), comb(2*q, q))
            self.assertLessEqual(trees[q], 4**q)
        # Noncommuting inverse products telescope in their actual order.
        def mul(a, b):
            return tuple(sum(a[2*i+k]*b[2*k+j] for k in (0, 1))
                         for i in (0, 1) for j in (0, 1))

        def chain(rows):
            a = (1, 0, 0, 1)
            for row in rows:
                a = mul(a, row)
            return a

        def sub(a, b):
            return tuple(x-y for x, y in zip(a, b, strict=True))

        def inv(a):
            w, x, y, z = a
            return tuple(F(v, w*z-x*y) for v in (z, -x, -y, w))

        a = [(3+j, 1, -j, 2) for j in range(9)]
        b = [(3+j, 2, -j-1, 4) for j in range(9)]
        aa, bb = list(map(inv, a)), list(map(inv, b))
        terms = [chain(bb[:j] + [mul(mul(bb[j], sub(a[j], b[j])), aa[j])] + aa[j+1:])
                 for j in range(len(a))]
        self.assertEqual(tuple(map(sum, zip(*terms))), sub(chain(bb), chain(aa)))
        self.assertNotEqual(chain(bb), chain(bb[::-1]))

    def test_heat_and_reversal_phases(self):
        # Use exp(2u) = 3 as an exact test, arbitrary paired ranks.
        for vals in product((-2, -1, 1, 2), repeat=4):
            if sum(vals) != 0:
                continue
            self.assertEqual(2*sum(v for v in vals if v > 0), sum(map(abs, vals)))
            for occupied in product((0, 1), repeat=len(vals)):
                direct = prod(F(3)**(v*k) for v, k in zip(vals, occupied))
                filled = prod(F(3)**v for v in vals if v > 0)
                excitations = prod(F(3)**(-abs(v)) for v, k in zip(vals, occupied)
                                   if bool(k) != (v > 0))
                self.assertEqual(direct, filled * excitations)
        for k in range(129):
            self.assertEqual(powers_of_i(k-k%2), ((-1)**comb(k, 2), 0))
        for counts in product(range(7), repeat=5):
            odd = sum(c % 2 for c in counts)
            internal = sum(comb(c, 2) for c in counts)
            self.assertEqual((-1)**comb(sum(counts), 2), (-1)**(internal+comb(odd, 2)))
            # Anti-linearity conjugates the source-order i before reflecting.
            self.assertEqual(powers_of_i(odd % 2 - (odd % 2) + odd),
                             powers_of_i(odd % 2 + 2*comb(odd, 2)))

    def test_calibration_and_response(self):
        self.assertEqual(F(2, 3)*3*F(1, 2), 1)
        # Preserve the full exponent after both gauge shifts.
        for base, local, y, kappa, action in product(range(-2, 3), repeat=5):
            if kappa <= 0:
                continue
            dq = -F(y, kappa)
            change = local-dq
            self.assertEqual(y + kappa*dq, 0)
            self.assertEqual(-(base-change)*action + (dq-local)*action, -base*action)
        # Abel summation including the two endpoints of each subinterval.
        beta = [F((j+30)**2+(-1)**j, j+30) for j in range(31)]
        responses = [F((-2)**(j % 7), 3+j) for j in range(len(beta))]
        for s in range(len(beta)-1):
            for t in range(s+1, len(beta)):
                direct = sum((responses[i+1]-responses[i])/beta[i+1] for i in range(s, t))
                by_parts = (responses[t]-responses[s])/beta[t] + sum(
                    (responses[i]-responses[s])*(1/beta[i]-1/beta[i+1]) for i in range(s+1, t))
                self.assertEqual(direct, by_parts)
        for k in product(range(-2, 3), repeat=4):
            k2 = sum(x*x for x in k)
            if not k2:
                continue
            angular = [F(x*x, k2) for x in k]
            self.assertEqual(sum(4-2+4*z for z in angular)/4, 3)
            for z in angular:
                self.assertEqual((2-4*z)-2+4*z, 0)
            self.assertEqual(sum(6*(2*z-1) for z in angular), -4*3)
        gauge = F(2, 16)*4*8*(F(1, 4)-F(4, 24)-1)
        matter = F(2, 16)*8*(F(16, 24)-F(16, 8)+F(8, 4))
        self.assertEqual((gauge, matter, gauge+matter), (F(-11, 3), F(2, 3), -3))
        self.assertEqual(F(2, 16)*3*8, -(gauge+matter))

    def test_common_mesh_and_stopping(self):
        for k1, k2, s1 in product(range(1, 8), range(1, 10), (2, 5, 11)):
            terminal = {}
            for depth in range(s1+1, s1+34):
                N2, rem = divmod(k1*(depth-s1), k2)
                ratio = 3**(k1*depth-k2*N2)
                self.assertEqual(ratio, 3**(k1*s1+rem))
                self.assertEqual(terminal.setdefault(depth % k2, ratio), ratio)
                self.assertLess(ratio, 3**(k1*s1+k2))
                for plane in (-5, 0, 1, 13):
                    self.assertEqual(((2*plane+1)*ratio) % 2, 1)
                for sigma in range(N2+1):
                    exponent = k1*s1+rem+k2*sigma
                    matched = exponent//k1
                    self.assertGreaterEqual(matched, s1)
                    self.assertLessEqual(matched, depth)
                    self.assertLess(abs(k1*(depth-matched) - k2*(N2-sigma)), k1)
                    # An intermediate torus can have different terminal sides.
                    n1 = 32*3**(k1+k2+1)
                    n2 = n1 * 3**(exponent - k1*matched)
                    self.assertEqual(n1 * 3**(k1*(depth-matched)), n2 * 3**(k2*(N2-sigma)))
        self.assertLess(F(11, 9), F(5, 4))
        self.assertLess(F(5, 16) + F(1, 100), F(1, 3))
        self.assertLess(F(11, 30) + F(1, 40), F(1, 2))
        self.assertLess(F(5, 400) + F(1, 100), F(1, 40))
        # Per-site scalar increments require a fourth power of the mesh ratio.
        for L in (3, 9, 27):
            for j in range(7):
                increments = [F((-1)**i, i+3) for i in range(j, j+9)]
                scalar = sum((32*L**i)**4*v for i, v in enumerate(increments, start=j))
                self.assertEqual(scalar/(32*L**j)**4,
                                 sum(L**(4*i)*v for i, v in enumerate(increments)))

    def test_periodic_lifts_and_all_spin_signs(self):
        # Unnormalized integer convolution in one coordinate at a time.
        for size, m in product((8, 16, 32), (4, 5, 7, 9)):
            w = box(3, m)
            a = [j*j-2*j+4 for j in range(size)]

            def extend(x):
                q, r = divmod(x, size)
                return (-1 if q % 2 else 1) * a[r]

            for ratio in (3, 9):
                big = [extend(x) for x in range(size*ratio)]
                small = [sum(c*extend(x+y) for y, c in w.items()) for x in range(size)]
                for x in range(len(big)):
                    actual = 0
                    for y, c in w.items():
                        u, v = divmod(x+y, len(big))
                        actual += (-1 if u % 2 else 1)*big[v]*c
                    block, pos = divmod(x, size)
                    self.assertEqual(actual, (-1)**block*small[pos])
            self.assertNotEqual(extend(2*size), -extend(0))
        for winding in product(range(-3, 4), repeat=4):
            self.assertEqual(prod(-1 if w % 2 else 1 for w in winding),
                             -1 if sum(winding) % 2 else 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
