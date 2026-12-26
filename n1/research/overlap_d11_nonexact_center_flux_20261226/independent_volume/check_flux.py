"""Exact finite checks for #907. No quadrature, sampled spectral extrapolation or RG."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod

import sympy as s

counts = Counter()
planes = tuple(combinations(range(4), 2))
bits = tuple(product((0, 1), repeat=4))
periods = tuple(product((0, 1), repeat=6))


def check(label, statement):
    if not statement:
        raise AssertionError(label)
    counts[label] += 1


def pf4(values):
    a, b, c, d, e, f = values
    return a * f - b * e + c * d


def lift(b):
    return (-b[0], *b[1:]) if pf4(b) == 2 else b


def form(values):
    mat = s.zeros(4)
    for (i, j), v in zip(planes, values):
        mat[i, j], mat[j, i] = v, -v
    return mat


def cartan_checks():
    for b in periods:
        m = lift(b)
        M = form(m)
        odd = pf4(b) % 2
        check("integral lift", tuple(z % 2 for z in m) == b and M.det() == odd)
        if odd:
            # Construct an integral symplectic basis without changing the metric.
            i, j = planes[next(k for k, z in enumerate(m) if z)]
            u, v = s.eye(4)[:, i], M[i, j] * s.eye(4)[:, j]

            def pair(x, y):
                return (x.T * M * y)[0]

            def residual(w):
                return w - pair(w, v) * u + pair(w, u) * v

            x, y = [residual(s.eye(4)[:, k]) for k in range(4) if k not in (i, j)]
            basis = s.Matrix.hstack(u, x, v, pair(x, y) * y)
            check("integral Darboux", abs(basis.det()) == 1 and
                  basis.T * M * basis == form((0, 1, 0, 0, 1, 0)))
        else:
            check("flat direction", M.nullspace() and M * M.nullspace()[0] == s.zeros(4, 1))

        # Use integers in angle units π/N². A constant flat phase drops out.
        for n in (2, 4, 96):
            if n == 96:
                check("positive collar bound", Fraction(22, 7 * n**2) < Fraction(1, 960))

            def angle(x, k):
                ordinary = sum(m[l] * x[i] for l, (i, j) in enumerate(planes) if j == k)
                seam = sum(m[l] * x[j] for l, (i, j) in enumerate(planes) if i == k)
                return ordinary - n * int(x[k] == n - 1) * seam

            def shift(x, k):
                return tuple((z + (i == k)) % n for i, z in enumerate(x))

            sample = range(n) if n <= 4 else (0, 31, 95)
            for x in product(sample, repeat=4):
                for l, (i, j) in enumerate(planes):
                    theta = (angle(x, i) + angle(shift(x, i), j)
                             - angle(shift(x, j), i) - angle(x, j))
                    wrap = int(x[i] == x[j] == n - 1)
                    check("Cartan corrected face", theta == m[l] * (1 - wrap * n**2)
                          and (theta + b[l] * wrap * n**2 - m[l]) % (2 * n**2) == 0)


def mul(x, y):
    a, b, c, d = x
    w, i, j, k = y
    return (a*w-b*i-c*j-d*k, a*i+b*w+c*k-d*j, a*j-b*k+c*w+d*i, a*k+b*j-c*i+d*w)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def projective_checks():
    units = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    cases = defaultdict(set)
    for Q in product(units, repeat=4):
        b = []
        for i, j in planes:
            comm = mul(mul(Q[i], Q[j]), inv(mul(Q[j], Q[i])))
            check("central commutator", comm[0] in (-1, 1))
            b.append(int(comm[0] < 0))
        chars = tuple(tuple(int(mul(mul(q, axis), inv(q))[c] < 0) for q in Q)
                      for c, axis in enumerate(units[1:], start=1))
        cases[tuple(b)].add(tuple(sorted(chars)))
    check("complete parity image", set(cases) == {b for b in periods if pf4(b) % 2 == 0})
    # All commuting labels are permitted at b=0. Only classify nontrivial periods.
    del cases[(0,) * 6]
    exceptional = set()
    for b, charsets in cases.items():
        check("unique color character set", len(charsets) == 1)
        chars, = charsets
        if (1, 1, 1, 1) in chars:
            exceptional.add(b)
        kernels = sum(symbol_check(tuple(t ^ 1 for t in color)) for color in chars)
        check("full 192-slot nullity", kernels == (4 if b in exceptional else 0))
    cuts = {tuple(x[i] ^ x[j] for i, j in planes) for x in bits if x[0] == 0 and any(x)}
    check("exactly seven AP cancellations", cuts == exceptional and len(cuts) == 7)
    single, = cases[(1, 0, 0, 0, 0, 0)]
    check("single magnetic mesh", sorted(4 - sum(c) for c in single) == [2, 3, 3])
    check("untwisted AP", symbol_check((1, 1, 1, 1)) == 0)
    print("Periodic-color obstruction (12,13,14,23,24,34):",
          ["".join(map(str, b)) for b in sorted(exceptional)])


# Donor YM/CF/Lattice/Cliff.lean:14-35, blob aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d.
I, E = s.I, s.eye(4)
gamma = (
    s.Matrix([[0, 0, 0, -I], [0, 0, -I, 0], [0, I, 0, 0], [I, 0, 0, 0]]),
    s.Matrix([[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]]),
    s.Matrix([[0, 0, -I, 0], [0, 0, 0, I], [I, 0, 0, 0], [0, -I, 0, 0]]),
    s.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]),
)
chir = s.diag(1, 1, -1, -1)
J = s.Matrix([[0, 1], [-1, 0]])
C = -s.diag(J, J) * chir


@lru_cache(None)
def symbol_check(eta):
    """Every spin matrix on one 2^4 color mesh, no floating point."""
    nullity = 0
    for bit in bits:
        # exp(i k_mu) = (-1)^bit_mu * i^eta_mu on the two-site circle.
        cos = [(-1)**b * (1 - e) for b, e in zip(bit, eta)]
        sin = [(-1)**b * e for b, e in zip(bit, eta)]
        w = -1 + sum(1 - c for c in cos)
        p2 = w**2 + sum(t*t for t in sin)
        L = sum((I * t * g for t, g in zip(sin, gamma)), s.zeros(4))
        H = chir * (w * E + L)
        check("actual Wilson square", H.H == H and (H * H).expand() == p2 * E and p2 >= 1)
        D = (E + chir * H / s.sqrt(p2)) / 2
        check("charge pairs k and -k", (D.T * C - C * D.H).expand() == s.zeros(4))
        val = (1 + w / s.sqrt(p2)) / 2
        check("actual half-overlap square", (D.H * D - val * E).expand() == s.zeros(4))
        check("GW", (chir*D + D*chir - 2*D*chir*D).expand() == s.zeros(4))
        if val == 0:
            check("zero spin block", D == s.zeros(4))
            nullity += 4
    return nullity


def pf(A):
    if not A.rows:
        return s.Integer(1)
    return sum((-1)**(j+1)*A[0, j]*pf(A.extract(
        [k for k in range(1, A.rows) if k != j],
        [k for k in range(1, A.rows) if k != j]))
        for j in range(1, A.rows) if A[0, j])


def source_checks():
    check("Clifford grading", prod(gamma) == chir)
    for a, b in product((-1, 1), repeat=2):
        spin = (E + a*I*gamma[0]*gamma[1]) * (E + b*I*gamma[2]*gamma[3]) / 4
        check("Landau spin line", spin.rank() == 1 and spin**2 == spin)
    # A real charge-skew cofactor fixture. A fixed orthogonal mixing prevents
    # a coordinate kernel from trivially enforcing the answer. This fixture is
    # an algebra test, separate from the literal 192-slot Fourier calculation.
    m = s.symbols("m")
    W = s.Matrix([[3, -4, 0], [4, 3, 0], [0, 0, 5]]) / 5
    rot = s.kronecker_product(W, s.eye(2))
    charge = s.diag(J, J, J)
    for pairs in (1, 3):
        P = rot * s.diag(*([1]*(2*pairs) + [0]*(6-2*pairs))) * rot.T
        D = s.eye(6) - P
        skew = charge * (D + m*P)
        R = s.expand(pf(skew)).coeff(m, 1)
        check("odd mass coefficient", s.expand(pf(skew)) == m**pairs and R == int(pairs == 1))
        flat = skew.subs(m, 0)
        T = s.zeros(6)
        for i, j in combinations(range(6), 2):
            rest = [k for k in range(6) if k not in (i, j)]
            T[i, j] = (-1)**(i+j-1) * pf(flat.extract(rest, rest))
            T[j, i] = -T[i, j]
        check("ordered cofactor sign", T == -R * P * charge.inv())
        check("quadratic source sign", -T == (pf(skew) * skew.inv()).applyfunc(
            lambda f: s.cancel(f).subs(m, 0)))
        for i in range(3):
            X = s.diag(*[int(j//2 == i) for j in range(6)])
            for force in (charge, charge * P):
                check("onsite force", ((X*force).T * T).trace() == R * (X*P).trace())
        check("top saturation", pf(flat.extract([], [])) == 1)


def fieldwise_pfaffians():
    # On the 2^4 mesh each color/momentum has four spin slots, so
    # the positive Majorana product contributes exactly v, the singular square.
    def bound(h, lower):
        ans = Fraction(1)
        for bit in bits:
            w = 3 - sum((-1)**b for b in bit[h:])
            assert w > 0
            n = 10**7
            root = isqrt((w*w+h)*n*n)
            denom = Fraction(root+int(lower), n)
            ans *= (1 + w/denom)/2
        return ans
    for h in (2, 3, 4):
        check("Pfaffian root enclosure", 0 < bound(h, True) <= bound(h, False) < 1)
    check("nonidentical flat Pfaffians",
          bound(3, True)**2 * bound(2, True) > bound(4, False)**3)


def covering_checks():
    c12, c34, w = s.symbols("c12 c34 w")
    cos2 = (2-c34-9*w/2)/c12
    check("modulation energy", s.expand(2-c34-c12*cos2) == 9*w/2)
    for depth in range(5, 17):
        N = 32 * 3**depth
        for r in (16 * 3, 16 * 3**3, 16 * 3**5):
            for first in (1, 2):
                sizes = [2*r, 2*r, first*r, first*r]
                k = [N // size for size in sizes]
                check("cover dimensions", all(n*j == N for n, j in zip(sizes, k)))
                periods = [k[i]*k[j] % 2 if (i, j) in [(0, 1), (2, 3)] else 0
                           for i, j in planes]
                check("pulled periods", periods == [1, 0, 0, 0, 0, first-1])
                check("degree times base", prod(k)*prod(sizes) == N**4)
    # A phase is recorded in units of π, modulo 2. AP on the cover means
    # a kth root of -1 on a cell, including for even multiplicity k.
    for k in (1, 2, 3, 6, 9, 18):
        phases = [(Fraction(2*j+1, k) % 2) for j in range(k)]
        check("AP fibers", len(set(phases)) == k and all(k*p % 2 == 1 for p in phases))


def minor_checks():
    # Squared clipped inequalities, including a moving two-slot kernel whose
    # fixed complementary minor can be zero. The price is then infinite.
    u = Fraction(1, 16)
    for e in (0, 1):
        for values in product((Fraction(0), u/2, u, 2*u, Fraction(1)), repeat=3):
            ts = tuple(sorted((Fraction(0),)*e + values))
            for m in (Fraction(0), u/3, u, 2*u, Fraction(1)):
                sig2 = [m*m + (1-m*m)*v*v for v in ts]
                clip2 = prod(max(u*u, x) for x in sig2)
                reduced2 = prod(sig2[e:])
                check("mass-reduced clip", clip2 >= reduced2 * max(u, m)**(2*e))
                for k in range(len(ts)+1):
                    check("all wedge prices", u**(2*k)*prod(sig2[k:]) <= clip2)
                check("reduced monotonic loss", reduced2 * prod(max(u*u, v*v) for v in values)
                      >= prod(v*v for v in values)*prod(max(u*u, x) for x in sig2[e:]))
    for a, b in ((1, 0), (0, 1), (3, 4), (5, 12)):
        O = s.Matrix([[a, -b], [b, a]]) / s.sqrt(a*a+b*b)
        for x in (s.Rational(1, 17), s.Rational(1, 2), 1):
            S = s.kronecker_product(O * s.diag(0, x) * O.T, s.eye(2))
            check("compressed minor inequality", 0 <= S[2:, 2:].det() <= x*x)


if __name__ == "__main__":
    print("SymPy", s.__version__)
    cartan_checks()
    projective_checks()
    source_checks()
    fieldwise_pfaffians()
    covering_checks()
    minor_checks()
    print(dict(sorted(counts.items())))
    print(sum(counts.values()), "independent finite checks passed")
