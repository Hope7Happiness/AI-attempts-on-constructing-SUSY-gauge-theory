"""Exact finite checks for Wilson bond sets, isometries and charge mixing."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, prod
import sympy as sp

counts = Counter()


def check(name, truth):
    if not truth:
        raise AssertionError(name)
    counts[name] += 1


def fusion(j, s):
    return range(abs(j-s), j+s+1, 2)


def scalar():
    for beta in (4, 5, 9, 22, 48, 64, 201, 4096):
        r = isqrt(beta-1)+1
        check("spacing", beta <= r*r and 4*r*r <= 9*beta)
        for j in range(1, 6*r+10):
            # Ratio lower bound after multiplying out four logarithms.
            idx = range(j//2, j)
            x = prod(1 + F(2*i+3, 2*beta) for i in idx)
            check("lower", x**4 >= (1+F(j, beta))**j)
            if j < r:
                check("small", F(j*j, beta) <= F(9, 4))
                continue
            s = r*(j//r)
            values = fusion(j, s)
            small = values[:r//2+1]
            check("weights", sum(k+1 for k in values) == (1+j)*(1+s))
            check("band", small[-1] <= 2*r and len(small) == r//2+1)
            check("dimension", 4*sum(k+1 for k in small) >= r*r)
            check("price", F(sum(k+1 for k in small), (j+1)*(s+1)) *
                  (1+F(s, r))**2 >= F(1, 8))
            check("grid", s <= j < s+r)
            check("bounded cost", sum(i+2 for i in range(2*r)) <= 8*beta)
    for j, s in product(range(26), repeat=2):
        # Haar radial integral with any finite character polynomial kernel.
        # Orthogonality turns the integral into coefficient extraction.
        def weights(l):
            return range(-l, l+1, 2)
        w = Counter(i+k for i, k in product(weights(j), weights(s)))
        contents = {i: w[i]-w[i+2] for i in range(j+s+1)}
        check("character", {i: n for i, n in contents.items() if n}
              == dict.fromkeys(fusion(j, s), 1))
        lam = lambda i: F(2, (i+1)**3)
        value = sum(n*(i+1)*lam(i) for i, n in contents.items())
        ratio = sum(F(i+1, (j+1)*(s+1))*lam(i)/lam(j)
                    for i in fusion(j, s))
        check("kernel", lam(j)*ratio == value/((s+1)*(j+1)))


def geometry():
    # A four-site ring includes both edge contacts and a cycle.
    edges = [(i, (i+1)%4) for i in range(4)]
    def parity(s):
        return tuple((s[i]+s[i-1])%2 for i in range(4))
    D = {}
    for a in product(range(2), repeat=4):
        D[parity(a)] = min(D.get(parity(a), 10), sum(a))
    for l in product(range(3), repeat=4):
        p = tuple(k%2 for k in l)
        for s in product(range(3), repeat=4):
            out = []
            for i in range(4):
                c = Counter(k for j in fusion(l[i], s[i-1])
                            for k in fusion(j, s[i]))
                check("tensor", sum((k+1)*n for k, n in c.items()) ==
                      (l[i]+1)*(s[i]+1)*(s[i-1]+1))
                check("difference", all(abs(k-l[i]) <= s[i]+s[i-1]
                                        for k in c))
                check("parity", all(k%2 == (l[i]+s[i]+s[i-1])%2 for k in c))
                out.append(c)
            check("multiplicities", prod(sum(c.values()) for c in out) <=
                  prod((k+1)**2 for k in s))
            q = tuple(next(iter(c))%2 for c in out)
            check("matching", ((p not in D and q not in D) or
                  (p in D and q in D and D[q] <= D[p]+sum(k%2 for k in s))))
    for beta in (4, 17):
        @lru_cache(None)
        def d(k):
            return (1+F(k, beta))**k
        for a in product(range(4), repeat=6):
            # Exponentiated inequalities in (4) and (8).
            p = prod(d(k) for k in a)
            check("translation potential", d(2*sum(a)) <= p**24)
            for b in (0, 2, 5):
                check("fusion potential", d(sum(a)+b) <= (p*d(b))**7)
    for a, b, j in product(range(8), repeat=3):
        # Matrix elements on one end of spin j sit in End(V_j).
        possible = set(k for r in fusion(j, j) for k in fusion(a, r))
        if b in possible:
            check("endomorphisms", a%2 == b%2 and abs(a-b) <= 2*j)


def matrices():
    q = sp.Rational
    I = sp.eye(2)
    P = sp.diag(1, 0)
    V = sp.Matrix([[q(3, 5), q(-4, 5)], [q(4, 5), q(3, 5)]])
    for k in (2, 3, 7):
        # Imaginary translation in a basis transverse to the projection.
        C = V*sp.diag(k, q(1, k))*V.H
        check("mixing", C*P != P*C and C.det() == 1)
        G = sp.diag(3, 5)
        kept = G*C*P*C.H*G.H
        check("range", (k*k*G*G.H-kept).is_positive_semidefinite)
        check("lost block", (k*k*G*P*G.H-kept)[1, 1] < 0)
        for n in (2, 3, 6):
            check("direct sum", sp.trace((G*G.H)**n) == 9**n+25**n)
        # Two distinct bond matrices at two values of the common configuration.
        # Tensor the appended slots and compress the non-diagonal kernel.
        H = sp.Matrix([[4, 1], [1, 2]])
        L = sp.Matrix([[2, 1], [1, 3]])
        F = sp.diag(1, 2, 4, 3)
        A = sp.zeros(64, 4)
        W = sp.Matrix([[0, sp.I], [sp.I, 0]])
        U = (I, V)
        D = (V, W)
        for i, j in product(range(2), repeat=2):
            r = 2*i+j
            col = sp.kronecker_product(U[i].vec(), D[j].vec())/2
            A[16*r:16*r+16, r] = col
        check("isometry", A.H*A == sp.eye(4))
        def times(A0, U0):
            return sp.Matrix(2, 2, lambda i, j:
                             A0[i, j]*sp.trace(U0[i].H*U0[j])/2)
        left = A.H*sp.kronecker_product(F*sp.kronecker_product(H, L)*F,
                                          sp.eye(16))*A
        right = F*sp.kronecker_product(times(H, U), times(L, D))*F
        check("joint compression", (left-right).expand() == sp.zeros(4))
        check("noncommuting density", F*right != right*F)


if __name__ == "__main__":
    scalar()
    geometry()
    matrices()
    print(dict(counts))
    print(sum(counts.values()), "exact electric and translation checks")
