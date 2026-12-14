"""Finite diagnostics for wilson_spectral_floor_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. Tests the geometry and
powers only, with no numerical replacement of the spectral law.
"""

from fractions import Fraction as Q
from itertools import product

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


# Four-dimensional maximum-norm shells, no enumeration of a large volume.
for R in range(2, 134):
    shells = [1]+[(2*k+1)**4-(2*k-1)**4 for k in range(1, R+1)]
    check(sum(shells) == (2*R+1)**4)
    size = sum(a*(R-k)**2 for k, a in enumerate(shells))
    check(R**6 <= 4*size <= 64*R**6)
    check((4*R+7)**4 <= 8**4*R**4)
    check(sum(shells) <= 3**4*R**4)
    for k in range(R+2):
        for j in (k-1, k, k+1):
            check(abs(max(R-j, 0)-max(R-k, 0)) <= 1)
    if R >= 32:
        for f in (Q(0), Q(1, 3), Q(7, 8)):
            t = 1/(16*(R+f))
            check(int(1/(16*t)) == R)
            check(4*R+3 <= 1/t and 1 <= 32*R*t)

# On a small torus, pack a proper subset in a nonlexicographic order.
# Verify disjointness of the exact nonzero sets enlarged by all eight hops.
for n, R in ((27, 2), (33, 3), (41, 4)):
    box = list(product(range(-R+1, R), repeat=4))
    hops = [(0, 0, 0, 0)]+[tuple(d if i == j else 0 for i in range(4))
                           for d, j in product((-1, 1), range(4))]
    footprint = {tuple(i+j for i, j in zip(x, e)) for x in box for e in hops}
    check(max(max(map(abs, x)) for x in footprint) == R)
    centers = [(i, j, (i+j)%n, (i*3+j*7)%n) for i, j in product(range(n), repeat=2)]
    centers.sort(key=lambda z: (z[0]+3*z[2]+5*z[3])%11)
    old, chosen = set(), []
    for x in centers:
        if any(max(min((a-b)%n, (b-a)%n) for a, b in zip(x, y)) <= 2*R+3
               for y in chosen):
            continue
        now = {tuple((a+b)%n for a, b in zip(x, z)) for z in footprint}
        check(old.isdisjoint(now) and len(now) == len(footprint))
        old.update(now)
        chosen.append(x)
    check(len(chosen)*(4*R+7)**4 >= len(centers))
    check(len(chosen) > 1)

# Integrate the step counting function of dyadically increasing ranks.
for j, p in product(range(1, 19), range(1, 8)):
    v = [Q(1, 2**k) for k in range(j, -1, -1)]
    ranks = [16**k for k in range(j+1)]
    s = sum((r-(ranks[k-1] if k else 0))*v[k]**(-2*p)
            for k, r in enumerate(ranks))
    check(s == ranks[-1]+sum(ranks[k]*(v[k]**(-2*p)-v[k+1]**(-2*p))
                            for k in range(j)))
    scale = (1 if p == 1 else (1+j if p == 2 else v[0]**(4-2*p)))
    check(ranks[-1]*scale <= 2*s <= 4*ranks[-1]*scale)
    lo = Q(1, 2**(4*j))**(2*p)
    check(lo > 0 and lo/v[0]**(2*p+2) <= v[0]**4)

print(f"Wilson spectral floor: {checks} exact checks passed")
