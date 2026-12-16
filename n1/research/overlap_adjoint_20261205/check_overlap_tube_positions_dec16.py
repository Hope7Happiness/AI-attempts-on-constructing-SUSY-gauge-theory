"""Tree-weighted stability and the differentiated matrix inverse at exact phase."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod

import sympy as s

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def det(X, I, J):
    return sum((-1)**sum(q[i] > q[j] for i, j in combinations(range(len(q)), 2))*
               prod(X[u, v] for u, v in zip(I, q)) for q in permutations(J))


def edge(i, j):
    return F(1, 13) if i//2 == j//2 else F(1, 2)


def tree(I, J):
    n = len(set(i//2 for i in I+J))
    return F(1, 2)**(n-1)*F(1, 13)**(len(I+J)-n)


def norm(X):
    return sum(edge(i, j)*x*x for (i, j), x in X.items())


def stability():
    for seed in range(11):
        T = {(i, j): F((i+2)*(j+seed+1) % 7-3, 5) for i, j in product(range(4), repeat=2)}
        A = {(i, j): F((i*j+3*j+seed*i) % 5-2, seed+10) for i, j in T}
        S = {i: T[i]+A[i] for i in T}
        for m in range(1, 5):
            base = diff = 0
            for I, J in product(combinations(range(4), m), repeat=2):
                t = abs(det(T, I, J))
                s = abs(det(S, I, J))
                w = tree(I, J)
                for P in permutations(J):
                    test("forest", w <= prod(edge(i, j) for i, j in zip(I, P)))
                base += w*t*t
                diff += w*(s-t)**2
            # Ordered multiplicity (m!)^2 cancels the squared m! bound.
            test("base", base <= norm(T)**m)
            test("stability squared", diff <= m*norm(A)*
                 sum(norm(T)**j*norm(S)**(m-1-j) for j in range(m)))


def resolvent():
    U = s.diag(1, s.I, -1, -s.I)
    def ad(X, j):
        for _ in range(j):
            X = U*X-X*U
        return X.expand()
    for e in range(1, 8):
        # Signed wrap and an unequal-link perturbation.
        H = s.Matrix([[1, 1, 0, -1], [1, 0, 1, 0], [0, 1, 0, 1], [-1, 0, 1, 1]])
        E = s.Matrix([[0, 1, 0, 1], [1, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]])/(e+2)
        X = (5*s.eye(4)-H-E).inv()
        Y = (5*s.eye(4)-H).inv()
        for j in range(4):
            out = s.zeros(4)
            for a in range(j+1):
                for b in range(j-a+1):
                    c = j-a-b
                    out += factorial(j)*ad(X, a)*ad(E, b)*ad(Y, c)/(
                        factorial(a)*factorial(b)*factorial(c))
            test("ordered product", out.expand() == ad(X-Y, j))


if __name__ == "__main__":
    stability()
    resolvent()
    for q, mode in product(range(40), (1, 2)):
        test("norm dyadic", sum(F(1+r, 2**(mode*r)) for r in range(q, q+60)) <=
             4*F(1+q, 2**(mode*q)))
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
