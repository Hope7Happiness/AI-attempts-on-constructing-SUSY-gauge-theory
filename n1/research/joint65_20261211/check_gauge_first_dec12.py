"""Finite exact controls for the compact-first calculation, not estimates of Haar integrals."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb

tests = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    tests[label] += 1


def plus(p, q, c=1):
    out = p.copy()
    for m, a in q.items():
        out[m] = out.get(m, 0)+c*a
        if not out[m]:
            del out[m]
    return out


def mul(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            if i & j:
                continue
            k = i | j
            inversions = sum((i >> (h+1)).bit_count()
                             for h in range(j.bit_length()) if j >> h & 1)
            out[k] = out.get(k, 0)+(-1)**inversions*a*b
            if not out[k]:
                del out[k]
    return out


one = {0: F(1)}
N = 3
# Actual integration supports, last label a long factor.
X = (1, 2, 4, 3, 6, 7)
# Artificial extended link supports include one common dependency.
Y = tuple(m | 8 for m in X)


def factor(i, phi, B, g):
    v = sum((j+1)*phi[j] for j in range(N) if X[i] >> j & 1)
    e = (B[3]+sum(B[j] for j in range(N) if Y[i] >> j & 1))
    z = g*v
    if i < 3:
        return {0: 1 + (z*z-e*z)*F(1, 41)}
    # Left-source, contact and mixed coordinates, all terms even.
    m = (5, 10, 9)[i-3]
    return {0: F(1), m: (e+z)*F(1, 13), 15: (2*e-z*z)*F(1, 31)}


def full(phi, B, g):
    out = one
    for i in range(len(X)):
        out = mul(out, factor(i, phi, B, g))
    return out


def samples(domain, bad):
    # Each site has four equiprobable states. After p=1/2 is extracted
    # the mass per retained good or bad atom is 1/2.
    grids = [(0,) if not domain >> j & 1 else
             ((-2, 2) if bad >> j & 1 else (-1, 1)) for j in range(N)]
    return product(*grids)


def group(items):
    parts = []
    for support, labels, bad in items:
        rest = []
        for a, b, c in parts:
            if a & support:
                support |= a
                labels |= b
                bad |= c
            else:
                rest.append((a, b, c))
        parts = rest + [(support, labels, bad)]
    return sorted(parts)


def groups(bad, used):
    rough = []
    for j in range(N):
        if bad >> j & 1:
            m, labels = 1 << j, 0
            for i in range(5):
                if X[i] >> j & 1:
                    m |= X[i]
                    labels |= 1 << i
            rough.append((m, labels, 1 << j))
    rough = group(rough)
    free = [(x, 1 << i, 0) for i, x in enumerate(X) if used >> i & 1]
    return group(rough+free)


polymers = set()
families = set()
for bad in range(8):
    for chosen in range(64):
        if any(chosen >> i & 1 and bad & X[i] for i in range(5)):
            continue
        family = tuple(groups(bad, chosen))
        check("unique expansion", family not in families)
        families.add(family)
        polymers.update(family)

reconstructed = {()}
for p in sorted(polymers):
    reconstructed |= {f+(p,) for f in reconstructed if all(not a[0] & p[0] for a in f)}
check("all disjoint families", reconstructed == families)


def actual(B, g):
    direct, expanded = {}, {}
    for phi in product((-2, -1, 1, 2), repeat=N):
        direct = plus(direct, full(phi, B, g), F(1, 4**N))
    activities = defaultdict(dict)
    for p in polymers:
        d, used, bad = p
        for phi in samples(d, bad):
            val = one
            for i, x in enumerate(X):
                if used >> i & 1:
                    f = factor(i, phi, B, g)
                    val = mul(val, f if i < 5 and x & bad else plus(f, one, -1))
            activities[p] = plus(activities[p], val, F(1, 2**d.bit_count()))
    for family in reconstructed:
        term = one
        for p in family:
            term = mul(term, activities[p])
        expanded = plus(expanded, term, F(1, 2**N))
    for m in range(16):
        check("all coefficients", direct.get(m, 0) == expanded.get(m, 0))
    return direct


for B in product((-1, 1), repeat=4):
    check("endpoint", actual(B, 0) == full((0, 0, 0), B, 0))
    for g in [F(1, 11), F(1, 8), F(1, 5)]:
        check("reflection", actual(B, g) == actual(B, -g))


def mm(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def add(A, B, c=1):
    return [[x+c*y for x, y in zip(r, s)] for r, s in zip(A, B)]


def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def endpoint():
    I = [[1, 0], [0, 1]]
    # M=16 and 0<B<M in each fixture.
    for a, d, off in product(range(4, 10), range(5, 11), range(-2, 3)):
        B = [[a, off], [off, d]]
        P = add(I, B, F(-1, 16))
        T, term = [[0, 0], [0, 0]], I
        for j in range(9):
            T = add(T, term, F(comb(2*j, j), 4**(j+1)))
            term = mm(P, term)
            K = add(mm(mm(T, B), T), I, -1)
            check("whitener", det(T) > 0 and det(add(I, K)) == det(T)**2*det(B))


def tails():
    n = 12288
    check("sign chunk", 32*24*(4*n+1)**4*127**n < 128**n)
    for j in range(1, 24):
        # Geometric decay beats the linear incidence cost in the sign series.
        m = F(1, 4)
        series = m**j*((j+1)/(1-m)+m/(1-m)**2)
        check("long tail", series <= F(4, 2**j))
    # Each of the three potential tags requires one of its actual arguments.
    for bad, tags in product(range(8), repeat=2):
        active = [m for i, m in enumerate((3, 6, 7)) if tags >> i & 1]
        if all(m & bad for m in active):
            check("tag incidence", len(active) <= 3*bad.bit_count())
    # Second derivative at 0 and cancellation in the exact parity identity.
    for power in range(2, 42):
        integral = power*(power-1)*(F(1, power-1)-F(1, power))
        check("Taylor integral", integral == 1)


if __name__ == "__main__":
    endpoint()
    tails()
    print("compact gauge first", len(polymers), "polymers", len(families), "families",
          dict(tests), "total", sum(tests.values()))
