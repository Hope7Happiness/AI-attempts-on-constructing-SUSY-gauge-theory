#!/usr/bin/env python3
"""Exact finite checks for the joint stress and charge calculations on #305.

Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
These verify algebra, support inequalities and the cited local files only.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from pathlib import Path
from random import Random
import re
import unittest


ROOT = Path(__file__).resolve().parent
PINS = {
    "overlap_joint_stress_ends_dec27.md": "70b2c09524ae103d6f4f09968730a8ff6917d5c0",
    "overlap_joint_stress_ends_review_dec27.md": "23e538bb9615b79437c8d5755a455d1d9684675e",
    "overlap_joint_stress_filter_dec27.md": "aa3664da5e10754451ca3e77d5b57a7651e5b7f6",
    "overlap_joint_stress_filter_review_dec27.md": "9d9a529f29eb989349842d8a9c89443ec5bd73ba",
    "overlap_joint_stress_freedom_dec27.md": "556ddf606ea744dcd424d074ad8f2401c87b7893",
    "overlap_joint_stress_freedom_review_dec27.md": "934f36206cbbc735a3288698bf0290fe85fa1f6c",
    "overlap_joint_stress_jets_dec27.md": "9ed6805a35efc5960c8a3c0f82d055fb0dea1b38",
    "overlap_joint_stress_jets_review_dec27.md": "aea90ee60c398eeeb08f175166412667faa6acab",
    "overlap_joint_stress_measured_dec27.md": "4ce4f2a83f8b636b03723e37bc880a1b0f563936",
    "overlap_joint_stress_measured_review_dec27.md": "15f50b8b78ad177ff8eb7d8aaf596777148befbe",
    "overlap_joint_stress_polarization_dec27.md": "b06d62a15c79d3fa6c583de635cfc99502ed052b",
    "overlap_joint_stress_polarization_review_dec27.md": "c93c0a597c10b5975c622cabd2dec5ec8ef6a618",
    "overlap_joint_stress_prepared_dec27.md": "9968e811981bda7224672023d0c50c130cc34489",
    "overlap_joint_stress_prepared_review_dec27.md": "c3cf8e6e4ca5c1092a2dc6d209ec066ba48e2e7b",
    "overlap_joint_stress_real_dec27.md": "2963efb39779780601048ba6d19fcc145df15187",
    "overlap_joint_stress_real_review_dec27.md": "d3962a0ff37f77bf7d30661b760ae6f54c0d1111",
    "overlap_joint_stress_strip_dec27.md": "40c69c612a2e1a577b0d0947da0c7f0fe7b9f679",
    "overlap_joint_stress_strip_review_dec27.md": "2933c9e2fff33e74e06a50574b2b941f0fa45e4d",
    "overlap_joint_stress_surface_dec27.md": "017fbb06adc8c1a9036107fe507a005e3f1ee0c5",
    "overlap_joint_stress_surface_review_dec27.md": "16eab26c0e285d7280d582944c0ec6f4384325b7",
    "overlap_joint_stress_symmetric_dec27.md": "96c925efc533d89c3d398527d501033624f470b0",
    "overlap_joint_stress_symmetric_review_dec27.md": "ee206c428cf9134cf012f095c435eb882958584f",
    "overlap_joint_stress_transport_dec27.md": "6dd0765ca4a57fba179b3266357d5bb04c8edb5f",
    "overlap_joint_stress_transport_review_dec27.md": "c677d0d90da3f4cd0cea363dd84407157d0dc458",
    "overlap_joint_stress_uniform_dec27.md": "a75ececd62d3174de146215912c010306ad13002",
    "overlap_joint_stress_uniform_review_dec27.md": "a79d5dcd9daa88e2e71210d6d61839b68562967b",
}
AXES = range(4)


def blob(path):
    data = path.read_bytes()
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def sign(indices):
    if len(set(indices)) != len(indices):
        return 0
    return (-1) ** sum(i > j for i, j in combinations(indices, 2))


def solve(a, b):
    """Gauss-Jordan solve over the rationals."""
    rows = [[Q(x) for x in row]+[Q(y)] for row, y in zip(a, b, strict=True)]
    for i in range(len(rows)):
        piv = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[i], rows[piv] = rows[piv], rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for j in range(len(rows)):
            if i != j and rows[j][i]:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i], strict=True)]
    return tuple(row[-1] for row in rows)


def monomials(k):
    for i in range(k+1):
        for j in range(k+1-i):
            for h in range(k+1-i-j):
                yield i, j, h, k-i-j-h


def shift(m, i, amount=1):
    return m[:i]+(m[i]+amount,)+m[i+1:]


def add(a, b, c=1):
    for m, v in b.items():
        a[m] = a.get(m, 0)+c*v
        if not a[m]:
            del a[m]


def d(a, *ix):
    for i in ix:
        a = {shift(m, i, -1): m[i]*v for m, v in a.items() if m[i]}
    return a


def times(a, *ix):
    for i in ix:
        a = {shift(m, i): v for m, v in a.items()}
    return a


def contract(column):
    s = {}
    for i in AXES:
        add(s, times(column[i], i))
    return s


def divergence_kernel_dim(deg):
    """Column elimination for p_mu L_mu,nu, using independent symmetric components."""
    basis = {}
    cols = 0
    for m in monomials(deg):
        for i in AXES:
            for j in range(i, 4):
                cols += 1
                col = {(j, shift(m, i)): 1, (i, shift(m, j)): 1}
                while col:
                    pivot = min(col)
                    if pivot in basis:
                        add(col, basis[pivot], -col[pivot])
                    else:
                        basis[pivot] = {u: Q(v, col[pivot]) for u, v in col.items()}
                        break
    return cols-len(basis)


def moment(start, length, j):
    """Moment of (s-start)^2 (start+length-s)^2 on one interval."""
    return sum(comb(j, l)*start**(j-l)*length**(l+5)*Q(2*factorial(l+2), factorial(l+5))
               for l in range(j+1))


def shifted_weights(n, start, length, target):
    moments = [moment(start, length, j) for j in range(2*n+1)]
    weights = solve([moments[i:i+n] for i in range(n)], [target**i for i in range(n)])
    return tuple(sum(w*moments[j+i] for i, w in enumerate(weights)) for j in range(n+1))


def cadd(z, w):
    return z[0]+w[0], z[1]+w[1]


def cmul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def star(z):
    return z[0], -z[1]


def poly(a, z):
    result = (0, 0)
    for u in reversed(a):
        result = cadd(cmul(result, z), u)
    return result


class Stress(unittest.TestCase):
    def test_sources_and_reviews(self):
        self.assertEqual(len(PINS), 26)
        citations = 0
        for name, expected in PINS.items():
            path = ROOT/name
            self.assertEqual(blob(path), expected, name)
            doc = path.read_text(encoding="utf-8")
            self.assertIn("693327be07b624cd7c98344da10f6c6bab533fbb", doc)
            if "_review_" in name:
                self.assertIn(PINS[name.replace("_review_", "_")], doc)
                self.assertRegex(doc, r"/root/(?:folded_review|heat_audit)")
                self.assertIn("ACCEPT", doc.upper())
            else:
                sources = re.findall(r"^\* \[.*?\]\(([^)]+\.md)\)\s+\*\*([0-9a-f]{40})\*\*\.",
                                     doc, re.M)
                self.assertEqual(len(sources), len(re.findall(r"^\* \[", doc, re.M)))
                citations += len(sources)
                for source, digest in sources:
                    self.assertEqual(blob(ROOT/source), digest, (name, source))
        self.assertEqual(citations, 120)

    def test_characters(self):
        # Count traces from the actual signed action on vector and two-form bases.
        counts = Counter()
        two = maps = 0
        for perm in permutations(AXES):
            for signs in product((-1, 1), repeat=4):
                if sign(perm)*prod(signs) < 0:
                    continue
                def power(i, k):
                    c = 1
                    for _ in range(k):
                        c, i = c*signs[i], perm[i]
                    return i, c

                def tr(k):
                    return sum(c for i in AXES for j, c in [power(i, k)] if j == i)

                def wedge(k):
                    result = 0
                    for i, j in combinations(AXES, 2):
                        x, s = power(i, k)
                        y, t = power(j, k)
                        if {x, y} == {i, j}:
                            result += sign((x, y))*s*t
                    return result

                v, v2, v4 = tr(1), tr(2), tr(4)
                w, w2 = wedge(1), wedge(2)
                self.assertEqual((2*w, 2*w2), (v*v-v2, v2*v2-v4))
                s = (v*v+v2)//2-1
                even = (w*w+w2)//2+2*s+w
                counts[abs(v), v2, v4, w, s, even] += 1
                two += w
                maps += w*even
        self.assertEqual(counts, {(4, 4, 4, 6, 9, 45): 2, (2, 0, 4, 2, 1, 5): 24,
                                   (1, 1, 1, 0, 0, 0): 64, (0, -4, 4, 2, -3, 1): 12,
                                   (0, 0, -4, 0, -1, -1): 48, (0, 4, 4, -2, 1, 5): 42})
        self.assertEqual((sum(counts.values()), two, maps), (192, 0, 384))
        self.assertEqual(6+24+85-40, 6+(40-16)+(69-24))

    def test_improvements_and_time_derivative(self):
        # Both divergences against every symmetric Hessian and every R component.
        bad = 0
        for a, b, j, v in product(AXES, repeat=4):
            if a > b:
                continue
            def h(i, k):
                return int(sorted((i, k)) == [a, b])
            first = sum((i == v)*h(i, j)-(i == j)*h(i, v) for i in AXES)
            third = sum(sign((i, j, k, v))*h(i, k) for i, k in product(AXES, repeat=2))
            self.assertEqual((first, third), (0, 0))
            bad += int(h(v, j) != 0)
        self.assertGreater(bad, 0)  # missing the trace term
        for j, v in product(AXES, repeat=2):
            self.assertEqual((3 == v)*(j == 3)-(3 == j)*(3 == v), 0)
            self.assertEqual(sign((3, j, 3, v)), 0)
        self.assertEqual(-Q(1, 2)*(-1)-(-Q(1, 2)), 1)

    def test_weighted_normal_shift(self):
        rng = Random(305)
        # d_j on f(x_i) Phi. Compare repeated direct directional differentiation
        # with the ordinary monomial coefficient obtained by the substitution.
        for length in range(1, 7):
            for _ in range(25):
                mass = [rng.randrange(1, 9) for i in range(length)]
                freq = [rng.randrange(-3, 5) for i in range(length)]
                slot = rng.randrange(length)
                r = [Q(m, sum(mass)) for m in mass]
                u = [freq[j]-r[j]*sum(freq) for j in range(length)]
                t = [int(i == slot)-r[i] for i in range(length)]
                self.assertEqual((sum(t), sum(u)), (0, 0))
                powers = [rng.randrange(3) for j in range(length)]
                c = {0: Q(1)}
                for j, degree in enumerate(powers):
                    for _ in range(degree):
                        out = {}
                        add(out, c, u[j])
                        add(out, {i+1: v for i, v in c.items()}, t[j])
                        c = out
                for m in (-2, 0, 3):
                    combined = [f+m*int(j == slot) for j, f in enumerate(freq)]
                    direct = prod((combined[j]-r[j]*sum(combined))**powers[j]
                                  for j in range(length))
                    self.assertEqual(direct, sum(v*m**i for i, v in c.items()))
                self.assertEqual(c.get(0, 0), prod(z**i for z, i in zip(u, powers, strict=True)))

    def test_root_merger(self):
        # Transport (3),(4), including the coefficient of the stress root.
        wrong = 0
        for masses in ((2, 5), (1, 2, 4), (4, 3, 1, 6)):
            total = sum(masses)
            for size in range(1, len(masses)+1):
                for subset in combinations(range(len(masses)), size):
                    m = sum(masses[i] for i in subset)
                    for axis in range(-1, len(masses)):
                        p = [int(i == axis) for i in range(len(masses))]
                        root = int(axis == -1)
                        common = sum(p)+root
                        inner = sum(p[i] for i in subset)
                        direct = root+inner-Q(m, total)*common
                        lifted = (1-Q(m, total))*root+sum(
                            p[i]-Q(masses[i], total)*sum(p) for i in subset)
                        self.assertEqual(direct, lifted)
                        wrong += int(direct != root+inner-Q(m+1, total+1)*common)
                        for j in subset:
                            t = Q(masses[j], m)
                            self.assertEqual(p[j], p[j]-t*inner+t*((root+inner)-root))
        self.assertGreater(wrong, 0)

    def test_jet_detection_and_shuffle(self):
        rng = Random(907)
        for n in range(2, 7):
            matrix = [[int(i == j)*(5*n)+rng.randrange(-2, 3) if i*j else int(i == j)
                       for j in range(n)] for i in range(n)]
            target = tuple(rng.randrange(-8, 9) for _ in range(n))
            residual = [sum(v*target[j] for j, v in enumerate(row)) for row in matrix]
            self.assertEqual(solve(matrix, residual), target)
        for bits in product((0, 1), repeat=5):
            for pattern in product(range(3), repeat=5):
                order = sorted(range(5), key=pattern.__getitem__)
                odd = [i for i in order if bits[i]]
                direct = sign(odd)
                two_steps = prod((-1)**(bits[i]*bits[j]) for i, j in combinations(range(5), 2)
                                 if (pattern[i] == 2 > pattern[j] or
                                     pattern[i] == 1 > pattern[j]))
                self.assertEqual(direct, two_steps)

    def test_symmetric_right_inverse(self):
        # All unit polynomial coefficients through degree six. Work in checked
        # integer multiples k(k-1) of K to keep the identities exact.
        wrong = 0
        for k in range(2, 7):
            for m in monomials(k):
                for row in AXES:
                    c = [{m: 1} if i == row else {} for i in AXES]
                    trace = contract(c)
                    first = {}
                    for j in AXES:
                        column, no_correction = [], []
                        for i in AXES:
                            a = {}
                            add(a, d(c[j], i), k)
                            add(a, d(c[i], j), k)
                            no_correction.append(a.copy())
                            add(a, d(trace, i, j), -1)
                            if j <= i:
                                first[i, j] = a.copy()
                            else:
                                self.assertEqual(a, first[j, i])
                            column.append(a)
                        target = {m: k*(k-1)} if j == row else {}
                        self.assertEqual(contract(column), target)
                        wrong += int(contract(no_correction) != target)
        self.assertGreater(wrong, 0)
        self.assertEqual([divergence_kernel_dim(l) for l in range(8)],
                         [0, 0, 20, 60, 126, 224, 360, 540])

    def test_double_contraction(self):
        # Produce kernel tensors from arbitrary symmetric forms on two-forms.
        rng = Random(191)
        pairs = list(combinations(AXES, 2))
        for l in range(2, 8):
            terms = [[{} for i in AXES] for j in AXES]
            for a, b in pairs:
                for c, e in pairs:
                    m = rng.choice(list(monomials(l-2)))
                    coeff = rng.randrange(-4, 5)
                    for u, v, r, s in ((a, b, c, e), (c, e, a, b)):
                        for i, j, t in ((u, v, 1), (v, u, -1)):
                            for k, h, z in ((r, s, 1), (s, r, -1)):
                                add(terms[j][h], times({m: coeff*t*z}, i, k))
            self.assertTrue(any(t for row in terms for t in row))
            for i in AXES:
                self.assertFalse(contract(terms[i]))
                for j in AXES:
                    self.assertEqual(terms[i][j], terms[j][i])
                    check = {}
                    for r, s in product(AXES, repeat=2):
                        b = d(terms[i][j], r, s)
                        add(b, d(terms[r][j], i, s), -1)
                        add(b, d(terms[i][s], r, j), -1)
                        add(b, d(terms[r][s], i, j))
                        add(check, times(b, r, s))
                    self.assertEqual(check, {m: l*(l+1)*v for m, v in terms[i][j].items()})

    def test_local_spin_and_pair_trace(self):
        for i, j in product(AXES, repeat=2):
            # For a general linear coefficient C, remove its symmetric part.
            c = [[Q(3*r+5*t+1) for t in AXES] for r in AXES]
            symmetric = (c[i][j]+c[j][i])/2
            action = c[i][j]-c[j][i]
            self.assertEqual(c[i][j], symmetric+action/2)
            self.assertEqual((c[i][j]-symmetric)-(c[j][i]-symmetric), action)
        # h_i h_j = x^a(1-x)^b at the measured pair. f=x^m.
        def beta(a, b):
            return Q(factorial(a)*factorial(b), factorial(a+b+1))
        for a, b, m in product(range(2, 7), range(2, 7), range(6)):
            trace = m*beta(a+m-1, b)
            chain = a*beta(a+m-1, b)-b*beta(a+m, b-1)
            self.assertEqual(2*trace+chain, trace)
            if m:
                self.assertNotEqual(2*trace+chain, 0)
                self.assertNotEqual(2*trace+chain, 2*trace)
        for u, v in product(range(6), repeat=2):
            self.assertEqual(sign(tuple(reversed(range(2*u))))*(-1)**u, 1)
            self.assertEqual((-1)**((2*u)*v), 1)

    def test_polarized_kernel(self):
        # For arbitrary complex vector polynomials the diagonal of K at (s,it)
        # is a square norm. Conjugating the continued displacement gives a
        # different polynomial. Check every diagonal Taylor coefficient too.
        rng = Random(9005)
        wrong = 0
        for n in range(1, 9):
            a = [(rng.randrange(-5, 6), rng.randrange(-5, 6)) for _ in range(n+1)]
            for s, t in product(range(-2, 3), repeat=2):
                for k in range(n+1):
                    b = [(comb(i, k)*x, comb(i, k)*y)
                         for i, (x, y) in enumerate(a) if i >= k]
                    v = poly(b, (s, t))
                    left = poly(list(map(star, b)), (s, -t))
                    self.assertEqual(cmul(left, v), (sum(x*x for x in v), 0))
                    wrong += int(cmul(star(poly(b, (s, -t))), v) != cmul(left, v))
                self.assertEqual(-(s-t)-(-s), (s+t)-s)
        self.assertGreater(wrong, 0)

    def test_heat_phases_and_slab_sign(self):
        # e^(-z(Eout-Ein)), z=s-it. Compute the coefficients on a Fourier mode
        # after integration by parts j times in t.
        wrong = 0
        for out, inp in product(range(6), repeat=2):
            e = out-inp
            derivative = phase = (1, 0)
            for j in range(11):
                self.assertEqual(cmul(derivative, phase), ((-e)**j, 0))
                wrong += int(cmul(derivative, star(phase)) != ((-e)**j, 0))
                derivative = cmul(derivative, (0, -e))
                phase = cmul(phase, (0, -1))
        self.assertGreater(wrong, 0)
        signs = set()
        for y, a, b in product((0, 1), repeat=3):
            total = (-1)**(y*(a+b))
            multiplied = (-1)**(y*a)*(-1)**(y*b)
            self.assertEqual(total-multiplied, 0)
            signs.add(total-(-1)**(y*b))
        self.assertEqual(signs, {0, -2, 2})
        self.assertEqual(cmul((0, 1), (0, -1)), (1, 0))

    def test_signed_endpoint_moments(self):
        # Finite smoothness polynomial weights are an exact integration
        # fixture for the Gram argument. The proof uses smooth bumps.
        for n in range(2, 10):
            for tau in (Q(3, 2), Q(4)):
                lo = shifted_weights(n, Q(1, 8), Q(1, 3), Q(0))
                hi = shifted_weights(n, tau+Q(1, 5), Q(1, 2), tau)
                for j in range(n):
                    self.assertEqual((lo[j], hi[j]), (int(j == 0), tau**j))
                    if j:
                        self.assertEqual((hi[j]-lo[j])/j, tau**j/j)
                self.assertNotEqual(lo[n], 0)
                self.assertNotEqual(hi[n], tau**n)
        for n in range(1, 24):
            for i in range(1, n+1):
                base = prod(abs(i-j) for j in range(1, n+1) if i != j)
                self.assertEqual(base, factorial(i-1)*factorial(n-i))

    def test_scales_and_energy_shift(self):
        for n in range(1, 42):
            scales = [2**j for j in range(n+1, 2*n+1)]
            self.assertEqual(sum(scales[i]**3 for i in range(n)),
                             8**(n+1)*(8**n-1)//7)
            self.assertEqual(sum(Q(1, r) for r in scales), Q(2**n-1, 4**n))
            norm = sum(Q(min(a, b), max(a, b))**3 for a in scales for b in scales)
            self.assertLessEqual(norm, Q(9*n, 7))
            self.assertEqual(norm, Q(9*n, 7)-Q(16, 49)*(1-Q(1, 8**n)))
            for a, b in combinations(scales, 2):
                cross = Q(a**3*b**3, b**3*b**3)
                self.assertEqual(cross, Q(a, b)**3)
                self.assertGreater(Q(a**3*b**3, b**2*b**3), cross)

    def test_temporal_and_spatial_support(self):
        for i in range(1, 100):
            theta = Q(i, 400)
            eps = (1-4*theta)/6
            self.assertLess(4*(theta+eps), 1-eps)
            self.assertGreater(4*(theta+(1-4*theta)/4), 1-(1-4*theta)/4)
            for j in range(9):
                gap = Q(1, 8)+Q(1, 8)-theta*Q(j, 8)
                self.assertGreater(gap, 0)
        for v in product(range(-3, 4), repeat=3):
            if any(v):
                self.assertGreater(4*max(t*t for t in v), sum(t*t for t in v))
        # Strictly bigger outer support, and a failed equal-radius fixture.
        for theta in (Q(1, 6), Q(1, 5)):
            for n in range(1, 18):
                bound = 2*(2+theta)*4**n
                self.assertGreater((1-theta)*8*4**n, bound)
                self.assertLess((1-theta)*4**n, bound)

    def test_filter_powers(self):
        for p in range(1, 51):
            sigma = 1+Q(1, 4*(p+1))
            alpha = 1/sigma
            self.assertGreater(alpha, Q(1, 2))
            self.assertEqual(alpha/(2*alpha-1), 1/(2-sigma))
            self.assertLess((p+1)/(2-sigma), 2*(p+1))
            self.assertEqual(2*(p+1)*(sigma-1), Q(1, 2))
            for j, l, g2 in product(range(24), (0, 1), (0, 1)):
                slow = 6-2*l-(p+2)*(6-g2+2*j)
                fast = -2*(p+2)+3-2*l-(3-g2)-2*j
                target = -2*p-2*l-2*j
                self.assertLessEqual(max(slow, fast), target)
                self.assertEqual(6-2*l-2*j-3-(3-g2), g2-2*l-2*j)
        # A fixed Gevrey exponent need not absorb the cost at growing p.
        self.assertGreater(2*(5+1)*(Q(4, 3)-1), 1)

    def test_side_cost_and_boost_weights(self):
        for n, c, b in product(range(2, 14), (2, 3, 5), (3, 7)):
            # Bound on the multiplier after the common moment subtraction.
            shift = 2*b*c+1
            self.assertLess(c**n*Q(b, shift)**(n-1), Q(c, 2**(n-1)))
            self.assertGreater(c**n*Q(b, b)**(n-1), c)
        for k, m, v, w in product(range(1, 9), range(1, 7), range(4), range(4)):
            # Multiply out the spin projectors before the common shell divisor.
            e2 = k*k+m*m
            for sq in (Q(k*k, m*m), 1+Q(k*k, m*m), Q(1)):
                bound = Q(e2*(4*v+2*w), 3*m**3)
                self.assertLessEqual(Q(2, m)*sq*Q(2*v+w, 3), bound)

    def test_noncommuting_telescope(self):
        # P_i are rational orthogonal matrices. Ordered telescoping keeps
        # the exact steps on the right. The order of the left factors matters.
        def mul(a, b):
            return tuple(tuple(sum(x*y for x, y in zip(row, col, strict=True))
                               for col in zip(*b, strict=True)) for row in a)
        def sub(a, b, factor=-1):
            return tuple(tuple(x+factor*y for x, y in zip(r, t, strict=True))
                         for r, t in zip(a, b, strict=True))
        one = ((1, 0), (0, 1))
        zero = sub(one, one)
        rotation = ((Q(3, 5), -Q(4, 5)), (Q(4, 5), Q(3, 5)))
        flip = ((0, 1), (1, 0))
        self.assertNotEqual(mul(flip, rotation), mul(rotation, flip))
        for n in range(1, 10):
            left = [rotation if i % 2 else flip for i in range(n)]
            right = [mul(rotation, rotation) if i % 3 else one for i in range(n)]
            def compose(seq):
                value = one
                for a in seq:
                    value = mul(a, value)
                return value
            accum = zero
            for i in range(n):
                mid = sub(left[i], right[i])
                term = mul(compose(left[i+1:]), mul(mid, compose(right[:i])))
                accum = sub(accum, term, 1)
            self.assertEqual(accum, sub(compose(left), compose(right)))

    def test_product_reduction_signs(self):
        # Moving the largest charge past a graded word gives only the
        # total parity after subtracting the exact compact commutators.
        for n in range(1, 7):
            for labels in product((0, 1), repeat=n):
                for i in range(n):
                    v = labels[i]
                    for split in range(i+1, n+1):
                        first = (-1)**(v*sum(labels[i+1:split]))
                        second = (-1)**(v*sum(labels[split:]))
                        self.assertEqual(first*second, (-1)**(v*sum(labels[i+1:])))
        # Insufficient speed of the time cutoff or coincident radii would
        # lose the support margin used before applying this algebra.
        for r in range(3, 21):
            self.assertLess(2*(1+3*r), Q(3, 4)*(1+r**4))
            self.assertGreater(2*(1+3*r), Q(3, 4)*r)


if __name__ == "__main__":
    unittest.main(verbosity=2)
