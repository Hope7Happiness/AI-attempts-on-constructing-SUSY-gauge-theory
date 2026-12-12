"""Finite exact checks for the two thermal measurement laws, with no samples."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

import sympy as s


counts = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def scalar_identities():
    x, c, nu = s.symbols('x c nu', positive=True)
    r, z = s.symbols('r z', real=True)
    b = (s.sqrt(x*x+c*c)-c)/x
    phi = s.sqrt(x*x+c*c)-x
    check("bessel_barrier", s.simplify(1-b*b-2*c*b/x) == 0)
    check("bessel_slope", s.simplify(s.diff(b, x)-c*b/(x*(x+phi))) == 0)
    check("phi_slope", s.simplify(s.diff(phi, x)+phi/(x+phi)) == 0)
    check("rationalization", s.expand(phi*(2*x+phi)-c*c) == 0)
    check("multiplier", s.expand(phi-s.Rational(3, 2)-x*(b-r)
                                 -(c-s.Rational(3, 2)+x*(r-1))) == 0)
    # Independent reduction of -2 lambda' - lambda'' by the Bessel ODE.
    y = s.Function("y")(x)
    a = 2*s.exp(-x)*y/x
    lhs = (x*x*(-2*s.diff(a, x)-s.diff(a, x, 2))/a).subs(
        s.diff(y, x, 2), (1+nu**2/x**2)*y-s.diff(y, x)/x)
    check("quaternion", s.simplify(lhs-(3*x*s.diff(y, x)/y-nu**2-2)) == 0)
    f = 1+2*z+2*z*z
    check("real_majorant", s.expand(f-(1+z)**2-z**2) == 0)
    check("real_majorant", s.expand(2*f-1-(1+2*z)**2) == 0)
    check("log_slope", s.simplify(z*s.diff(s.log(f)/2, z)-z*(1+2*z)/f) == 0)
    for n, den in product(range(-250, 251), range(1, 25)):
        u = Q(n, den)
        check("envelope", abs(u*(1+2*u)) <= 2*(1+2*u+2*u*u))
        check("envelope", 1+2*u+2*u*u <= (1+2*abs(u))**2)
    # SU(2) characters as Laurent polynomials in exp(i theta).
    for l in range(96):
        weights = list(range(-l, l+1, 2))
        terms = Counter(j+1 for j in weights)
        terms.subtract(j-1 for j in weights)
        check("character", {j: a for j, a in terms.items() if a}
              == {l+1: 1, -l-1: -1})
        check("character_second", 3*sum(j*j for j in weights) == l*(l+1)*(l+2))
    for k in range(1, 51):
        check("tail_threshold", 36**2 >= 15**2*(1+Q(36, 64*k))+2*36*15-15**2)


def open_covariances():
    # Exact tree-free projection in a 2^4 box, including all orientations.
    points = list(product(range(2), repeat=4))
    edges = [(x, i) for x in points for i in range(4) if not x[i]]
    faces = [(x, i, j) for x in points for i, j in combinations(range(4), 2)
             if not x[i] and not x[j]]

    def move(x, i):
        return tuple(a+int(i == j) for j, a in enumerate(x))

    B = s.zeros(len(faces), len(edges))
    for n, (x, i, j) in enumerate(faces):
        for a, v in [((x, i), 1), ((move(x, i), j), 1),
                     ((move(x, j), i), -1), ((x, j), -1)]:
            B[n, edges.index(a)] = v
    A = s.Matrix.hstack(*B.columnspace())
    P = A*(A.T*A).inv()*A.T
    check("curl_rank", P.trace() == len(edges)-len(points)+1)
    check("projection", P*P == P == P.T and P*B == B)
    for time in range(4):
        idx = [n for n, (x, i, j) in enumerate(faces) if time in (i, j)]
        C = P.extract(idx, idx)
        h = [n for n, (x, i) in enumerate(edges) if i != time]
        G = B.extract(idx, h)
        check("horizontal", G*G.T == 2*s.eye(len(idx)))
        check("whitening", (12*C-s.eye(len(idx))).is_positive_definite)
        for i, j in combinations(range(len(idx)), 2):
            for u, v in product(range(-4, 5), repeat=2):
                energy = u*u*C[i, i]+v*v*C[j, j]+2*u*v*C[i, j]
                check("complement", 0 <= energy <= u*u+v*v)


def packing():
    for n in range(3, 9):
        full = list(product(range(n), repeat=3))
        pattern = [(full[0], 0), (full[1], 0), (full[-1], 1), (full[n], 1)]
        occupied = set()
        for x in full:
            bonds = {(tuple((a+b) % n for a, b in zip(x, y)), i) for y, i in pattern}
            if occupied.isdisjoint(bonds):
                occupied.update(bonds)
                check("packing", len(bonds) == len(pattern))
        check("density", len(occupied)*len(pattern) >= n**3)


if __name__ == "__main__":
    scalar_identities()
    open_covariances()
    packing()
    print("electric thermal law", dict(counts), "total", sum(counts.values()))
