"""Finite, exact checks for the static comparison and holonomy tail."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product, permutations
from math import prod
import sympy as s

counts = Counter()


def check(tag, yes):
    if not yes:
        raise AssertionError(tag)
    counts[tag] += 1


def labels():
    for beta in (1, 4, 23, 137):
        q = lambda j: 1+F(j, 216*beta)
        potential = [prod((q(j) for j in range(15, k+1)), start=F(1))
                     for k in range(101)]
        for k in range(15, 85):
            for b in range(k+1):
                for c in range(abs(b-2), b+3, 2):
                    check("reduction", (k-2)%2 == k%2 and c%2 == b%2
                          and k-2+c <= k+b)
                    check("drop", potential[k]*potential[b]
                          <= q(k)**4*potential[k-2]*potential[c])
            if k >= 30:
                check("half list", potential[k]**2 >=
                      (1+F(k, 432*beta))**k)
                check("log concavity", (1+F(k, 432*beta))**432 >=
                      1+F(k, beta))
        for k in range(2*beta+1):
            x = F(k, beta)
            if k <= beta:
                check("log lower", x/(1+x) >= x/2)
            for eps in (F(1, 10**6), F(1, 10**7)):
                c = F(1, 6912)
                if k <= beta:
                    check("square", eps*k-c*k*k/(8*beta)
                          <= 2*beta*eps**2/c)
                else:
                    check("linear", eps <= c/8)
        N = 256*beta
        check("strict factor", q(15)**N > 9)
    for k in range(15):
        d = Counter({k%2: 1})
        for _ in range(k//2):
            e = Counter()
            for a, n in d.items():
                for b in range(abs(a-2), a+3, 2):
                    e[b] += n
            d = e
        check("highest spin", d[k] == 1)
        check("dimensions", sum((a+1)*n for a, n in d.items()) ==
              (1+k%2)*3**(k//2))


def kinetic():
    # Ordered SU(2) path on a two-value space per bond, with positive
    # nondiagonal kinetic square roots. Check the two-line reordering.
    q = s.Rational
    u = s.Matrix([[q(3, 5), q(4, 5)], [-q(4, 5), q(3, 5)]])
    v = s.diag((3+4*s.I)/5, (3-4*s.I)/5)
    w = s.Matrix([[0, s.I], [s.I, 0]])
    check("noncommuting", u*v != v*u)
    for mats in (((u, v), (w, u)), ((v, w), (u, v))):
        pairs = []
        roots = (s.Matrix([[3, 1], [1, 2]]), s.Matrix([[4, -1], [-1, 2]]))
        for (a, b), h in zip(mats, roots):
            check("unitary", (a.H*a).expand() == (b.H*b).expand() == s.eye(2))
            pairs.append({(i, j): h*s.diag(a[i, j], b[i, j])*h.inv()
                          for i, j in product(range(2), repeat=2)})
        first, last = pairs
        H = s.kronecker_product(*roots)
        K = H.inv()
        W, V, reverse, middle, mixed = [s.zeros(4) for _ in range(5)]
        for i, j in product(range(2), repeat=2):
            X = s.diag(*[(b*a)[i, j] for a, b in product(*mats)])
            f, g = H*X*K, K*X*H
            W += f.H*f/2
            V += g.H*g/2
            mixed += g.H*f/2
            D = s.zeros(4)
            for k in range(2):
                D += s.kronecker_product(first[k, j], last[i, k])
            check("path order", (D-f).expand() == s.zeros(4))
            for k, l in product(range(2), repeat=2):
                a, b = first[k, j], first[l, j].H
                c, d = last[i, k], last[i, l].H
                reverse += s.kronecker_product(a*b, c*d)/2
                middle += sum((s.kronecker_product(x, y) for x, y in
                               product((b*a, a*b-b*a), (d*c, c*d-d*c))),
                              s.zeros(4))/2
        check("inverse square", mixed.expand() == s.eye(4))
        check("dual", (V-reverse).expand() == s.zeros(4))
        check("reorder", (middle-V).expand() == s.zeros(4))
        check("commuting false", (W-V).expand() != s.zeros(4))
        for r in range(1, 12):
            z = s.Matrix([1, s.I, r, 2-r])
            a, b = [(z.H*X*z)[0].expand() for X in (W, V)]
            check("column CS", a*b >= (z.H*z)[0]**2)


def matching():
    sites = ((1, 4, 0), (7, 0, 2), (4, 3, 2), (2, 2, 1),
             (3, 5, 7), (1, 6, 1), (6, 6, 6), (0, 0, 0))

    def d(i, j):
        return sum(min(abs(a-b), 8-abs(a-b)) for a, b in zip(i, j))

    @lru_cache(None)
    def best(xs):
        if not xs:
            return 0
        return min(d(xs[0], xs[i])+best(xs[1:i]+xs[i+1:])
                   for i in range(1, len(xs)))

    for k in range(0, 9, 2):
        for xs in combinations(sites, k):
            check("matched paths", best(xs) == min(
                sum(d(a, b) for a, b in zip(ys[::2], ys[1::2]))
                for ys in permutations(xs)))
    for x, y, a in product(range(1, 7), repeat=3):
        for n in (3, 7, 11):
            z = x**n
            p = F(a, 9)**n
            f = p*z*F(y, 7)
            g = p*z*F(7-y, 7)
            t = p*min(f, g)
            check("four summands", z+f+g+t <= z*(1+p)**2)
    for k in range(18):
        for i in range(4):
            powers = sum((-1)**(k*f)*(-1)**(i*f) for f in (0, 1))
            check("center projection", powers == 2*int(k%2 == i%2))


if __name__ == "__main__":
    labels()
    kinetic()
    matching()
    print(dict(counts))
    print(sum(counts.values()), "exact distance and holonomy checks")
