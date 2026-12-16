"""Exact mixed chiral minors and undivided positive-exponent coefficients."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod

import sympy as s

checks = Counter()
J = s.Matrix([[0, 1], [-1, 0]])
units = [s.eye(2), J, s.diag(s.I, -s.I), s.Matrix([[0, s.I], [s.I, 0]])]


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


def clean(A):
    return A.applyfunc(s.expand)


def subsets(S):
    return [I for k in range(len(S)+1) for I in combinations(S, k)]


def slots(rows):
    return [2*i+k for i in rows for k in (0, 1)]


def rot(i, j, W):
    R = s.eye(6)
    for k in (i, j):
        R[2*k:2*k+2, 2*k:2*k+2] = 3*s.eye(2)/5
    R[2*i:2*i+2, 2*j:2*j+2] = 4*W/5
    R[2*j:2*j+2, 2*i:2*i+2] = -4*W.H/5
    return R


def integral(hp, hm, turns):
    plus = rot(1, 2, units[2])*rot(0, 1, units[1]) if turns else s.eye(6)
    minus = rot(0, 2, units[3])*rot(1, 2, units[0]) if turns else s.eye(6)
    E, F = plus[:, :2*hp], minus[:, :2*hm]
    P = s.diag(E*E.H, F*F.H)
    L = s.zeros(6)
    red = s.Integer(1)
    for j in range(3-max(hp, hm)):
        t = s.Rational(2+j, 3)
        red /= 1+t*t
        L += t*plus[:, 2*(j+hp):2*(j+hp+1)]*units[j]*minus[:, 2*(j+hm):2*(j+hm+1)].H
    K = s.zeros(12)
    K[:6, 6:] = L
    K[6:, :6] = -L.H
    D = clean((s.eye(12)+K).inv()-P)
    check("GW", clean(D.H*D-(D+D.H)/2) == s.zeros(12))
    check("kernel", clean(D*P) == s.zeros(12))
    C = s.diag(*([-J]*3+[J]*3))
    A = clean(C*D)
    check("charge", A.T == -A)
    signs = [-1]*3+[1]*3

    @lru_cache(None)
    def pf(S):
        if not S:
            return s.Integer(1)
        return s.expand(sum((-1)**(i+1)*A[S[0], v]*pf(S[1:i]+S[i+1:])
                            for i, v in enumerate(S) if i and A[S[0], v]))

    labels = range(6)
    # Division by Pf(C) implements the positive orientation in this
    # odd number of toy spin blocks. No division by the vacuum Pfaffian.
    raw = {}
    for I in subsets(labels):
        remaining = tuple(slots([i for i in labels if i not in I]))
        raw[I] = pf(remaining)*prod(signs[i] for i in I)/prod(signs)
    rankloss = 0
    for S in subsets(labels):
        b = sum((-1)**(len(S)-len(I))*raw[I] for I in subsets(S))
        X = slots([i for i in S if i < 3])
        Y = slots([i-3 for i in S if i >= 3])
        check("positive", b.is_real and b >= 0)
        if len(X)-2*hp != len(Y)-2*hm or len(X) < 2*hp:
            check("imbalance", b == 0)
            continue
        top = L.extract(X, Y).row_join(E[X, :])
        bottom = (-F[Y, :].H).row_join(s.zeros(2*hm, 2*hp))
        T = top.col_join(bottom)
        minor = s.expand(T.det(method="domain-ge"))
        check("minor", minor >= 0 and b == red*minor)
        rankloss += int(minor == 0)
    return rankloss


def expansion():
    # Noncommuting unit quaternions enter both alternating slots.
    for a, b, c in product(range(4), repeat=3):
        L = s.Matrix.vstack(units[a].row_join(units[b]),
                            units[c].row_join(units[(a+b+1) % 4]))
        E, F = s.Matrix.vstack(3*units[0], 4*units[1])/5, s.Matrix.vstack(units[2], s.zeros(2))
        for hp in (0, 1):
            def amplitude(X, Y):
                T = (X.H*L*Y).row_join(X.H*E[:, :2*hp])
                T = T.col_join((-F[:, :2*hp].H*Y).row_join(s.zeros(2*hp)))
                return s.sqrt(s.expand(T.det(method="domain-ge")))
            rows = [s.eye(4)[:, :2], s.eye(4)[:, 2:]]
            Q = (3*rows[0]*units[b]+4*rows[1]*units[c])/5
            upper = sum(amplitude(X, Y) for X, Y in product(rows, repeat=2))
            check("expansion", amplitude(Q, Q) <= 16*upper/25)


if __name__ == "__main__":
    for turns in (False, True):
        loss = sum(integral(hp, hm, turns) for hp, hm in ((0, 0), (2, 0), (0, 2), (1, 1)))
        if not turns:
            check("lost rank", loss > 0)
    expansion()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
