"""Thermal half-shift, edge replacement on the full four-label graph and dyadic costs."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

import sympy as s

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def trees():
    edges = list(combinations(range(4), 2))
    options = [E for E in combinations(edges, 3) if len(set(sum(E, ()))) == 4]
    test("all trees", len(options) == 16)
    def minimum(x):
        return min(prod(x[e] for e in E) for E in options)
    for positions in product(range(4), repeat=4):
        roots = {e: F(abs(positions[e[0]]-positions[e[1]]), 4) for e in edges}
        initial = minimum(roots)
        for e in edges:
            old = roots[e]
            i, j = e
            roots[e] = max(F(1, 8), F(abs(positions[i]//2-positions[j]//2), 2))
            new = minimum(roots)
            for pairs in (((0, 2), (1, 3)), ((0, 3), (1, 2))):
                weight = prod(roots[p] for p in pairs if p != e)
                test("replacement", abs(new-initial) <= weight*abs(roots[e]-old))
            initial = new
        test("floor", initial > 0)


def thermal():
    q = s.symbols("q", real=True)
    D = (1-s.cos(q)+s.I*s.sin(q))/2
    test("circle", s.trigsimp(s.expand(D*s.conjugate(D)-s.re(D))) == 0)
    test("inverse pole", s.limit(q*(1/D-1), q, 0) == -2*s.I)
    test("centered", s.limit(1/D-1+2*s.I/q, q, 0) == 0)
    for N in (8, 16, 24, 32):
        for j in range(4):
            z = s.I**j
            root = ((1+s.I)/s.sqrt(2))**j
            test("alias", z**N == 1)
            test("antiperiodic", s.simplify(root**4) == (-1)**j)
            A = [(2*l+1)**3-l for l in range(N)]
            def value(A):
                return (root*sum(z**l*A[l] for l in range(N))).expand()
            start = value(A)
            for k in range(1, 7):
                A = [A[l]-A[l-1] for l in range(N)]
                test("cyclic differences", s.expand(value(A)-(1-z)**k*start) == 0)
    for b in (3, 9, 27, 81):
        N = 32*b
        test("strength", F(2*N, b+1) == F(64*N, N+32))
        for m in range(6):
            test("cell factors", (F(2, b+1)*N**4)**(2*m) ==
                 F(2, b+1)**(2*m)*N**(8*m))


def dyadic():
    for p in (3, 4):
        for j in range(40):
            out = sum(2**(p*k)*(1+F(2**k, 2**j))**(-6) for k in range(90))
            test("pointwise", out <= 4*2**(p*j))
            test("squared mesh", sum(F((1+l)**2, 4**l) for l in range(j, j+75))
                 <= 3*F((1+j)**2, 4**j))
            test("log cube", sum((1+l)**2 for l in range(j+1)) <= (1+j)**3)


if __name__ == "__main__":
    thermal()
    trees()
    dyadic()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
