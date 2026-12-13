"""Exact checks of the translated-square induction, including narrow strips."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

import sympy as sp

count = 0


def check(x):
    global count
    assert x
    count += 1


rng = Random(1305)
for level in range(1, 7):
    b, ell = 3**level, 3**(level-1)
    widths = [3**t for t in range(level+1)]
    for sides in product(widths, repeat=4):
        rho = F(prod(sides), b**4)
        child = tuple(min(ell, x) for x in sides)
        frac = F(prod(child), ell**4)
        H = 3**sides.count(b)
        check(H*frac == 81*rho)
        check(H*frac/81**2 == rho/81)
        check(H*(H-1)*frac/(2*81) <= 40*rho)
        for j in range(4):
            selected = [i for i in range(3) if (i+1)*ell > b-sides[j]]
            check(len(selected) == (3 if sides[j] == b else 1))
            for i in selected:
                check(max(0, b-sides[j]-i*ell) == ell-child[j])
            if len(selected) == 1:
                continue
            for L in widths[:-2]:
                tau = F(L, ell)
                check(2*tau*frac <= 1)
                check(2*(3*tau*frac+tau*frac)*frac+2*tau*frac**2
                      == 10*tau*frac**2)
                check((3*L)*prod(child)//ell-L*prod(child)//ell ==
                      2*tau*prod(child))

    for L0 in widths[:-1]:
        strips = [range(L0)]
        L = L0
        while L < ell:
            strips.append(range(L, 3*L))
            L *= 3
        check([x for strip in strips for x in strip] == list(range(ell)))
        for strip in strips[1:]:
            check(len(strip) == 2*strip.start)
            check(all(ell-1-g < ell-strip.start for g in strip))

    # One-dimensional root and site counts. The four directions factor.
    for n in (2, 3, 4):
        N = n*b
        for y in range(3):
            for x in range(N):
                check((x-y*ell) % b < b)
            coarse = Counter((x+k*b+y*ell) % N for x in range(N) for k in range(n))
            fine = Counter((x+k*ell) % N for x in range(N) for k in range(3*n))
            check(len(coarse) == len(fine) == N)
            check(all(fine[i] == 3*coarse[i] == 3*n for i in range(N)))
            for width in widths[:-1]:
                for z in (0, 1, ell-1, N-1):
                    hits = sum(t for root, t in coarse.items()
                               if (z-root) % N in range(ell-width, ell))
                    check(hits == n*width)
                    check(F(hits, N)*F(width, ell) == F(width, ell)**2/3)
        if ell >= 3:
            p = (ell//3)**3
            check(2187*ell*p*n**4 == N**4)
            for L in widths[:-1]:
                check(F(N**4, L*p) == 2187*n**4*F(ell, L))

# Matrix unit decomposition, disjoint supports and variance on masked columns.
rot = [
    sp.eye(3), sp.diag(-1, 1, -1),
    sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]]),
    sp.Matrix([[3, 4, 0], [-4, 3, 0], [0, 0, 5]])/5,
]
zero = sp.zeros(3)
for _ in range(24):
    u, v, w, x, y, z, g = rng.choices(rot, k=7)
    Y = sp.Matrix.hstack(u, v, zero, zero, zero, zero)/3
    Z = sp.Matrix.hstack(zero, zero, w, x, y, zero)/3
    check(Y*Z.T == zero)
    rho, tau = sp.Rational(1, 3), sp.Rational(1, 3)
    check(Y*Y.T == 2*tau*rho*sp.eye(3))
    check(Z*Z.T == rho*sp.eye(3))
    total = sp.zeros(Y.cols)
    for i, j in product(range(3), repeat=2):
        e = sp.zeros(3)
        e[i, j] = 1
        U = z*e*w.T
        T = Y.T*U*Z
        A = T+T.T
        check(T*T == sp.zeros(Y.cols))
        check(A*A == rho*Y.T*U*U.T*Y+2*tau*rho*Z.T*U.T*U*Z)
        # Orthogonal residual projections factor the PSD difference in (4).
        B = (sp.eye(3)-U*U.T)*Y
        D = (sp.eye(3)-U.T*U)*Z
        check(rho*B.T*B+2*tau*rho*D.T*D == rho*Y.T*Y+2*tau*rho*Z.T*Z-A*A)
        total += g[i, j]*A
    full = Y.T*z*g*w.T*Z
    check(total == full+full.T)
    a = sp.Matrix.hstack(u, zero, zero, zero, zero, zero)/3
    f = Y-a
    check(2*(Y.T*Y+a.T*a)-f.T*f == (Y+a).T*(Y+a))

# Scale iteration after replacing the fixed constants by larger ones.
for n, inv, a, t in product((32, 96, 288), (2, 10, 30), range(1, 33), range(1, 18)):
    eta = F(1, 3**inv)
    check((3*n)**4*eta/81 == n**4*eta)
    check((a+2*t)**2 >= a*a+t*(a+1))
    check((1+2*t*inv)**2 <= 9*t*t*inv*inv)
print(count, "exact assertions")
