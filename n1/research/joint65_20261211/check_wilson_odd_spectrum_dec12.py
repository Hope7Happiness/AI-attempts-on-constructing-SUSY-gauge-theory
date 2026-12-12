"""Exact finite checks of the odd spectral comparison."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

checks = Counter()


def check(k, test):
    assert test, k
    checks[k] += 1


def adj(x):
    return tuple(zip(*x))


def mul(*args):
    a = args[0]
    for b in args[1:]:
        a = tuple(tuple(sum(x*y for x, y in zip(r, col)) for col in adj(b)) for r in a)
    return a


def scale(t, a):
    return tuple(tuple(t*v for v in r) for r in a)


def add(a, b):
    return tuple(tuple(x+y for x, y in zip(r, s)) for r, s in zip(a, b))


def sub(a, b):
    return add(a, scale(-1, b))


def diag(*v):
    return tuple(tuple(Q(x*(i == j)) for j in range(len(v))) for i, x in enumerate(v))


def centers():
    # First use positive rational B^(1/2) and L, generally noncommuting.
    # Check the entrywise consequence on separate rational singular bases.
    for u, v in product(range(1, 6), repeat=2):
        L, invL = diag(u, v), diag(Q(1, u), Q(1, v))
        H = ((Q(4), Q(1)), (Q(1), Q(4)))
        invH = scale(Q(1, 15), ((4, -1), (-1, 4)))
        B, invB = mul(H, H), mul(invH, invH)
        G, T = mul(H, L), mul(L, B, L)
        W = ((2, -1), (u+v, 3))
        P = ((3, v), (u, -2))
        W1 = mul(invB, P, B)
        R, R1 = mul(H, W, invH), mul(H, W1, invH)
        M, M1 = mul(adj(G), R, G), mul(adj(G), R1, G)
        E = sub(mul(invL, W, L), mul(L, P, invL))
        check("exact remainder", mul(T, E, T) == sub(mul(M, T), mul(T, M1)))
        check("weighted adjoint", mul(invH, adj(R), H) == mul(invB, adj(W), B))
        check("paired transfer", mul(G, T) == mul(G, adj(G), G))
        check("wrong order control", mul(T, E, T) != sub(mul(T, M), mul(M1, T)))
    U, V = scale(Q(1, 5), ((3, -4), (4, 3))), scale(Q(1, 13), ((5, 12), (-12, 5)))
    for x, y in product(range(1, 7), repeat=2):
        G = mul(U, diag(x, y), adj(V))
        T = mul(adj(G), G)
        X, Y = ((1, 2), (-1, 1)), ((3, 4), (-2, 7))
        M, M1 = mul(adj(G), X, G), mul(adj(G), Y, G)
        invT = mul(V, diag(Q(1, x*x), Q(1, y*y)), adj(V))
        E = mul(invT, sub(mul(M, T), mul(T, M1)), invT)
        X, Y, E = mul(adj(U), X, U), mul(adj(U), Y, U), mul(adj(V), E, V)
        for i, j in product(range(2), repeat=2):
            a, b = (x, y)[i], (x, y)[j]
            s = Q(b*b, a*a+b*b)
            c = Q(a*b, a*a+b*b)
            check("bounded entry", s*X[i][j]-(1-s)*Y[i][j] == c*E[i][j])
            check("arithmetic mean", 0 < c <= Q(1, 2))


def car():
    # Local odd terms with disjoint supports graded by all preceding modes.
    size = 6

    def act(mask, j):
        return mask ^ (1 << j), (-1)**((mask & ((1 << j)-1)).bit_count())

    def word(mask, sites):
        val = 1
        for j in reversed(sites):
            mask, t = act(mask, j)
            val *= t
        return mask, val
    labels = [(x,) for x in range(size)]+[(j, j+1, j+2) for j in range(size-2)]
    for a, b in product(labels, repeat=2):
        if set(a).intersection(b):
            continue
        for mask in range(1 << size):
            c, u = word(mask, a+b[::-1])
            d, v = word(mask, b[::-1]+a)
            check("odd support", c == d and u+v == 0)
    for n in range(3, 24):
        f = [(7*j*j-3*j) % 17-9 for j in range(n)]
        for z in range(n):
            check("displacement", sum(abs(x*f[(j+z) % n]) for j, x in enumerate(f))
                  <= sum(x*x for x in f))


def measures():
    for N in (7, 13, 36, 45):
        tau = (Q(1, 9), Q(1), Q(1), Q(3, 2), Q(7))
        p = [t**N/sum(s**N for s in tau) for t in tau]
        for i, j in product(range(len(tau)), repeat=2):
            r = tau[j]/tau[i]
            s = r/(1+r)
            m = p[i]+p[j]
            for k in range(9):
                check("moment", s*s*m*r**(2*k) == (1-s)**2*m*r**(2*k+2))
            for t in range(N+1):
                check("thermal readout", m*r**t/(1+r**N) == p[i]*r**t)
            check("logistic", p[i]/m == 1/(1+r**N))
    # Endpoints and polynomial uniqueness on a grid including zero.
    for s in (0, 1):
        for a, b in product(range(4), repeat=2):
            check("endpoint", (s**2*a == (1-s)**2*b) == ((a if s else b) == 0))
    grid = [Q(0), Q(1, 16), Q(1, 3), Q(1), Q(7, 5), Q(30)]
    for v, r in product(grid, repeat=2):
        check("even interpolation", prod((r*r-t*t)/(v*v-t*t) for t in grid if t != v)
              == (r == v))


if __name__ == "__main__":
    centers()
    car()
    measures()
    print(dict(checks))
    print("Total", sum(checks.values()))
