"""Exact augmented minor sums with both chiral kernels and noncommuting entries."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod

import sympy as s

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1

units = (s.eye(2), s.diag(s.I, -s.I), s.Matrix([[0, 1], [-1, 0]]),
         s.Matrix([[0, s.I], [s.I, 0]]))


def rot(n, i, j, q):
    U = s.eye(2*n)
    for v in (i, j):
        U[2*v:2*v+2, 2*v:2*v+2] = 3*s.eye(2)/5
    U[2*i:2*i+2, 2*j:2*j+2] = 4*q/5
    U[2*j:2*j+2, 2*i:2*i+2] = -4*q.H/5
    return U


def slots(I):
    return [2*i+d for i in I for d in (0, 1)]


def elem(S, m):
    return sum(prod(B) for B in combinations(S, m))


def tree(sites):
    # A finite nondecreasing test weight with a nonzero contact.
    return F(1, 7)**(len(sites)-len(set(sites))) * F(2, 3)**max(0, len(set(sites))-1)


def experiment(n, hp, hm, turned):
    basis = range(n)
    plus = minus = s.eye(2*n)
    if turned:
        for i in range(n-1):
            plus = rot(n, i, i+1, units[(i+1) % 4])*plus
            minus = minus*rot(n, i, i+1, units[(i+2) % 4])
    E, G = plus[:, :2*hp], minus[:, :2*hm]
    L, A = s.zeros(2*n), s.zeros(2*n)
    spectrum = []
    for l in range(n-max(hp, hm)):
        P = plus[:, 2*(l+hp):2*(l+hp+1)]
        Q = minus[:, 2*(l+hm):2*(l+hm+1)]
        c = s.Rational(2+l, 3)
        d = c*(1+c*c)
        W = P*units[(3*l+1) % 4]*Q.H
        A += c*W
        L += d*W
        spectrum.append(d*d)
    test("orthogonal", E.H*L == s.zeros(2*hp, 2*n) and L*G == s.zeros(2*n, 2*hm))

    def minor(M, I, J):
        X, Y = slots(I), slots(J)
        T = M.extract(X, Y).row_join(E[X, :])
        T = T.col_join((-G[Y, :].H).row_join(s.zeros(2*hm, 2*hp)))
        value = s.expand(T.det(method="domain-ge"))
        test("quaternion determinant", value.is_Rational and value >= 0)
        return value

    sites = [i//2 for i in basis]
    w = {(i, j): tree([sites[i], sites[j]]) for i, j in product(basis, repeat=2)}
    A2 = {(i, j): s.expand(A[2*i:2*i+2, 2*j:2*j+2].det())
          for i, j in product(basis, repeat=2)}
    x = F(2, 7)
    H = x*x*sum(w[p]*A2[p] for p in w)
    soft = {}
    for m in range(len(spectrum)+1):
        kp, km = hp+m, hm+m
        cost = sum(comb(kp, p)*comb(km, p)*factorial(p) for p in range(m+1))
        mass = weighted = 0
        for I, J in product(combinations(basis, kp), combinations(basis, km)):
            soft[I, J] = minor(L, I, J)
            mass += soft[I, J]
            val = minor(A+L, I, J)
            w0 = tree([sites[i] for i in I+J])
            weighted += x**(kp+km)*val*w0
            terms = []
            for p in range(m+1):
                for U, V in product(combinations(I, p), permutations(J, p)):
                    R = tuple(i for i in I if i not in U)
                    S = tuple(j for j in J if j not in V)
                    test("forest", w0 <= prod(w[e] for e in zip(U, V)))
                    terms.append(soft[R, S]*prod(A2[e] for e in zip(U, V)))
            test("matching count", len(terms) == cost)
            test("squared expansion", val <= cost*sum(terms))
        test("forced rows and columns", mass == elem(spectrum, m))
        rhs = sum(H**p/factorial(p)*elem([x*x*v for v in spectrum], m-p)
                  for p in range(m+1))
        test("weighted minors", weighted <= cost*x**(hp+hm)*rhs)


if __name__ == "__main__":
    test("noncommuting", units[1]*units[2] == -units[2]*units[1] == units[3])
    for n in (2, 3, 4):
        for hp, hm in product(range(n+1), repeat=2):
            if (hp+hm) % 2 == 0:
                for turn in (True, False):
                    experiment(n, hp, hm, turn)
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
