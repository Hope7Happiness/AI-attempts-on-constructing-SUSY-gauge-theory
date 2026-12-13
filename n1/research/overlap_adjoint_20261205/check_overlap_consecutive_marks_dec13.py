"""Paired determinant polynomials, direct skew pivots and ordered mass tests."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb, prod
from random import Random

import sympy as sp

count = 0


def check(test):
    global count
    assert test
    count += 1


def coefficients(v, selected):
    values = [1]
    for i, x in enumerate(v):
        y = [u*x for u in values]
        if i in selected:
            y.append(0)
            for h, u in enumerate(values):
                y[h+1] += u*(1-x)
        values = y
    return values


for n in range(1, 9):
    for v in combinations_with_replacement([F(0), F(1, 9), F(1, 2), F(1)], n):
        full = coefficients(v, range(n))
        for l in range(1, n+1):
            windows = [coefficients(v, range(i, i+l)) for i in range(n-l+1)]
            for j in range(1, l+1):
                run = [prod((1-x if i <= h < i+j else x) for h, x in enumerate(v))
                       for i in range(n-j+1)]
                seq = [w[j] for w in windows]
                check(run == sorted(run, reverse=True))
                check(seq == sorted(seq, reverse=True))
                check(all(r <= y <= comb(l, j)*r for y, r in zip(seq, run)))
                check(full[j] <= comb(n, j)*seq[0] <= comb(n, j)*full[j])
                if not v[0]:
                    check(not any(seq[1:]))
                for k in range(1, n//l+1):
                    avg = sum(seq[i*l] for i in range(k))/k
                    check(sum(seq[:k])/(k*l) <= avg <= sum(seq[:k])/k)


def pf(A):
    # Pivot on one pair and form the exact skew Schur complement.
    result = sp.Integer(1)
    while A.rows:
        i = next((j for j in range(1, A.cols) if A[0, j]), None)
        if i is None:
            return 0
        if i != 1:
            A = A.copy()
            A.row_swap(1, i)
            A.col_swap(1, i)
            result = -result
        value = A[0, 1]
        result *= value
        p, q = A[0, 2:], A[1, 2:]
        A = A[2:, 2:]+(q.T*p-p.T*q)/value
    return result


rng = Random(305)
e = sp.Matrix([[0, 1], [-1, 0]])
R = sp.Rational
I = sp.eye(2)


def frame(n):
    # Real quaternionic rotations, including non-scalar off-diagonal blocks.
    result = sp.eye(2*n)
    for _ in range(2*n):
        i, j = rng.sample(range(n), 2)
        a = slice(2*i, 2*i+2)
        b = slice(2*j, 2*j+2)
        h = rng.choice([e, I, -I, -e])
        z = sp.eye(2*n)
        z[a, a] = z[b, b] = R(3, 5)*I
        z[a, b] = R(4, 5)*h
        z[b, a] = -R(4, 5)*h.T
        result = result*z
    return result


for n, l in [(3, 1), (3, 2), (4, 2), (4, 3)]:
    J = sp.diag(*([e]*n))
    C = sp.diag(-J, J)
    for zeros in range(n+1):
        U, V = frame(n), frame(n)
        for A in (U, V):
            check(A*A.T == sp.eye(2*n) and A*J == J*A)
        B = V[:2*l, :]
        probs = {}
        for chosen in combinations(range(n), l):
            rows = [2*i+j for i in chosen for j in range(2)]
            coeff = B[:, rows].det()
            check(coeff >= 0)
            probs[chosen] = coeff
        check(sum(probs.values()) == 1)
        for i in range(n):
            check(sum(t for rows, t in probs.items() if i in rows) ==
                  sp.trace(B[:, 2*i:2*i+2].T*B[:, 2*i:2*i+2])/2)
        z = [R(rng.randint(1, 9), 5) for _ in range(n)]
        L = B*sp.diag(*[q*I for q in z])*B.T
        val = sum(t*prod(z[k] for k in rows) for rows, t in probs.items())
        check(val**2 == L.det() and val > 0)
        u = [R(n-i-1, 2) for i in range(n)]
        v = [0 if i < zeros else 1/(1+x*x) for i, x in enumerate(u)]
        diag = sp.diag(*[x*I for x in v])
        off = sp.diag(*[x*y*I for x, y in zip(u, v)])
        O = sp.diag(U, V)
        D = O*sp.BlockMatrix([[diag, -off], [off, diag]]).as_explicit()*O.T
        check(D.T*C == C*D and D+D.T == 2*D.T*D)
        mask = sp.diag(sp.eye(2*l), sp.zeros(2*(n-l)))
        P = sp.diag(mask, mask)
        xs = [R(i, l+3) for i in range(l+2)]
        samples = [(1-x)**(2*l)*pf(C*(D+x/(1-x)*P))/pf(C) for x in xs]
        actual = sp.Matrix([[x**(2*i) for i in range(l+1)] for x in xs[:-1]]).inv()*sp.Matrix(samples[:-1])
        check(sum(c*xs[-1]**(2*i) for i, c in enumerate(actual)) == samples[-1])
        check(actual[0] == prod(v))
        first = coefficients(v, range(l))
        for j, c in enumerate(actual):
            check(0 <= c <= first[j])
            if zeros == 0:
                bound = sum(t*coefficients(v, rows)[j] for rows, t in probs.items())
                larger = sum(t*coefficients(v, range(min(rows), min(rows)+l))[j]
                             for rows, t in probs.items())
                check(c <= bound <= larger <= first[j])
            else:
                W = O[:, list(range(2*zeros))+list(range(2*n, 2*n+2*zeros))]
                S = W.T*P*W
                check(c**2 <= S.det()*first[j]**2)
                check(c <= sp.trace(S)*first[j]/(4*zeros))
                if j < zeros:
                    check(c == 0)
print(count, "exact assertions")
