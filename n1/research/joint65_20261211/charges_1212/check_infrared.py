"""Finite spectral controls of the graph-norm test. No physical IR assertion."""
from fractions import Fraction as F
from itertools import product
from math import comb
from collections import Counter

checks = Counter()


def verify(key, statement):
    if not statement:
        raise AssertionError((key, checks[key]))
    checks[key] += 1


# A rational positive transfer spectrum. Amplitudes can have either sign.
# A second mark on the other side of the kinetic step restores the power d.
for q in (F(1), F(2, 3), F(1, 17)):
    for d in range(3, 35):
        for w in product(range(-2, 3), repeat=2):
            for phase in (-1, 1):
                S = w[0] + phase*w[1]
                marked = S*q
                verify("half steps", marked**2 * (q*q)**(d-1) == S*S*(q*q)**d)
                if S and q < 1:
                    verify("shift control", marked**2*(q*q)**d != S*S*(q*q)**d)

# Spatial difference multiplier for compact rows at complex unit phases.
# Gaussian rational arithmetic as pairs.
def multiply(u, v):
    return u[0]*v[0]-u[1]*v[1], u[0]*v[1]+u[1]*v[0]


def add(u, v):
    return u[0]+v[0], u[1]+v[1]


def phase_sum(row, z):
    v = (0, 0)
    for x in reversed(row):
        v = add(multiply(v, z), (x, 0))
    return v


for b in range(1, 21):
    row = [min(b, i, 4*b-i) for i in range(4*b+1)]
    for z in [(1, 0), (-1, 0), (0, 1), (F(3, 5), F(4, 5))]:
        v = row
        for l in range(6):
            y = [a-c for a, c in zip(v+[0], [0]+v)]
            verify("finite differences", phase_sum(y, z) ==
                   multiply(phase_sum(v, z), (1-z[0], -z[1])))
            v = y
    verify("reference cube", (2*(b//2)+1)**3 >= F(b**3, 8))

# Measure on a phase cube with density |theta|_infinity^p. Exact shell mass.
for p in range(1, 9):
    for n in range(9):
        b = 2**n
        volume = lambda s: F(24, p+3)*s**(p+3)
        inner = volume(F(1, b))
        verify("borderline", b**6*inner == F(24, p+3)*F(2)**(n*(3-p)))
        if p == 3:
            verify("constant floor", b**6*inner == 4)
        mass = inner
        for j in range(1, n+1):
            s = F(2**j, b)
            increment = volume(s)-volume(s/2)
            mass += increment
            for k in [7, 11, 16]:
                lhs = b**6*increment / (1+2**(j-1))**k
                rhs = 2**k*F(1, 2**((k-6)*j))*volume(s)/s**6
                verify("dyadic shells", 0 < lhs <= rhs)
        verify("total mass", mass == volume(F(1)))

# On each fixed normalized lattice improvement of derivative order >=2,
# the squared graph estimate decreases at least by 1/2 on doubling radius.
for l, q in product(range(6), repeat=2):
    ratio = F(2)**(3-2*(l+q))
    verify("surface scaling", (ratio <= F(1, 2)) == (l+q >= 2))
print(dict(checks), sum(checks.values()))
