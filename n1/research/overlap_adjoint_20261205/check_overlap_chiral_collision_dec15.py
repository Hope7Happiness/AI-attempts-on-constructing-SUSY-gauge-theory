"""Finite exact diagnostics for overlap_chiral_collision_dec15.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod

tally = Counter()


def check(kind, result):
    if not result:
        raise AssertionError(kind)
    tally[kind] += 1


def transform(data, frequencies):
    # Gaussian integers as real and imaginary parts, with period four.
    out = {}
    for p in frequencies:
        v = [0]*4
        for x, a in data.items():
            v[sum(t*u for t, u in zip(p, x)) % 4] += a
        out[p] = v[0]-v[2], v[1]-v[3]
    return out


def stencil(table, indices):
    new = {}
    for p, val in table.items():
        result = [0, 0]
        for i, j in indices:
            for c in range(2):
                result[c] += 2*val[c]
            for sign in (-1, 1):
                q = list(p)
                q[i] = (q[i]+sign) % 4
                if j is not None:
                    q[j] = (q[j]-sign) % 4
                b = table[tuple(q)]
                for c in range(2):
                    result[c] -= b[c]
        new[p] = tuple(result)
    return new


def fourier():
    g = list(product(range(4), repeat=4))
    axes = [(i, None) for i in range(4)]
    chord = [0, 2, 4, 2]
    # One pair, all four axes. Add an unbounded-at-collision test mass.
    data = {x: 1 + (10**48 if not any(x) else 0) for x in g}
    out = stencil(transform(data, g), axes)
    for n in g:
        rhs = 8 if not any(n) else -int(sum(min(i, 4-i) for i in n) == 1)
        check("pair", out[n] == (256*rhs, 0))
    # Four labels on one axis. The other three axes are fixed.
    pairs = list(combinations(range(4), 2))
    data = {x: prod(i+1 for i in x)+(10**33 if len(set(x)) < 4 else 0)
            for x in g}
    weight = {x: prod(chord[(x[i]-x[j]) % 4] for i, j in pairs) for x in g}
    a = transform(data, g)
    b = a
    for r in (1, 2, 3):
        for pair in pairs:
            a = stencil(a, [pair])
        for pair in reversed(pairs):
            b = stencil(b, [pair])
        expected = transform({x: data[x]*weight[x]**r for x in g}, g)
        for n in g:
            check("differences", a[n] == b[n] == expected[n])
    for x in g:
        check("diagonals", (weight[x] == 0) == (len(set(x)) < 4))


def subtraction():
    # Polynomial jets on the real chart at intersecting diagonals.
    for d, r in [(2, 1), (2, 3), (4, 1), (4, 2)]:
        M = comb(d, 2)
        l = 2*r*M
        for x in combinations([F(i, 16) for i in range(-4, 5)], d):
            edges = list(combinations(x, 2))
            chords = [(u-v)**2 for u, v in edges]
            delta = min(chords)
            w = [q**(-r*M-1) for q in chords]
            w = [a/sum(w) for a in w]
            check("weights", sum(w) == 1)
            residual = 0
            for j, (u, v) in enumerate(edges):
                # Taylor through degree l applied to v^(l+1) at u.
                poly = sum(comb(l+1, i)*u**(l+1-i)*(v-u)**i
                           for i in range(l+1))
                value = v**(l+1)-poly
                check("jets", value == (v-u)**(l+1))
                residual += w[j]*value
            check("division", (residual/prod(chords)**r)**2 <= M*M*delta)
    # A scaled near-diagonal atom can overwhelm any prescribed finite list.
    for r in range(1, 13):
        n = 16*r*r
        check("escaping", 2**n*F(16, n**2)**r > n)


def powers():
    for k in range(1, 9):
        for v in range(1, 7):
            masses = {n: F(v**n, factorial(n)) for n in (2, 2*k)}
            for z in (F(7, 9), F(-2), F(3, 19)):
                ratio = (z**(2*k)*factorial(2*k)*masses[2*k] /
                         (z*z*2*masses[2])**k)
                check("ordered", ratio == 1)
                check("even", ((z*v)**(2*k)+(-z*v)**(2*k))/2 == (z*v)**(2*k))
                check("odd", (z*v)**(2*k+1)+(-z*v)**(2*k+1) == 0)


if __name__ == "__main__":
    fourier()
    subtraction()
    powers()
    print(dict(tally))
    print(sum(tally.values()), "exact checks passed")
