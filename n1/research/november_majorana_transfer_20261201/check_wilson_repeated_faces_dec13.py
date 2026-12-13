"""Exact checks for wilson_repeated_faces_dec13.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


# Last layer is the only possibly nondyadic jump. A nonzero label
# has the displayed chord threshold for the whole weight.
for i in range(2, 64):
    for p in range(1, 4):
        radii = [F(p, 2**i)]
        while 2*radii[-1] <= 1:
            radii.append(2*radii[-1])
        radii.append(F(2))
        for a, b in zip(radii, radii[1:]):
            check(a < b <= 4*a)
            check(a*a/16 >= b*b/256)
            check(a*a/32 >= b*b/512)
check((1+F(1, 2))/2 == F(3, 4))
check(2*(1-F(3, 4)) == F(1, 2))
check(F(1, 512)-F(1, 1024) == F(1, 1024))

# Face incidence in a periodic chain of reflected closed cells.
# A point can be shared, a directed edge never is.
def images(n, L, edge, index):
    labels = []
    for i in range(n):
        x = i*L + (index if not i % 2 else L-index-edge)
        labels.append(x % (n*L))
    return set(labels)


for n in (8, 16, 24, 40):
    for L in (1, 2, 8, 9, 16):
        for edge in (0, 1):
            remaining = set(range(n*L))
            for i in range(L+1-edge):
                here = images(n, L, edge, i)
                check(here <= remaining)
                remaining -= here
                check(len(here) == (n//2 if not edge and i in (0, L) else n))
            check(not remaining)
        for i, j in combinations(range(4), 2):
            for corner in product((0, 1), repeat=4):
                counts = []
                for q, sign in enumerate(corner):
                    edge = int(q in (i, j))
                    counts.append(len(images(n, L, edge, sign*(L-edge))))
                check(prod(counts) == n**4//4)
                check(prod(counts) >= (n//2)**4)
                check(F(prod(counts), (n*L)**4) >= F(1, 16*L**4))

# Simultaneous unit cuts. Sum the complete replicated log weights
# over all starting points, with varying radii, all six orientations.
for N in (2, 4, 6, 8):
    weights = [0]*(N**4)
    total = 0
    for i, j in combinations(range(4), 2):
        for site in product(range(N), repeat=4):
            level = (2*i+3*j+sum((q+3)*p for q, p in enumerate(site))) % 5
            w = (4**level if level else 0)
            total += w
            for a, b in product((0, 1), repeat=2):
                cell = list(site)
                s, t = [q for q in range(4) if q not in (i, j)]
                cell[s] = (cell[s]-a) % N
                cell[t] = (cell[t]-b) % N
                pos = sum(x*N**q for q, x in enumerate(cell))
                weights[pos] += w*N**4//4
    check(sum(weights) == total*N**4)
    check(all(w == 0 or w >= N**4//16 for w in weights))

# A length strictly above beta^(1/2) works for the dense alternative.
for q in (1760, 2200, 4400, 8800):
    ell = F(1, 2)+F(1, q)
    check(4*ell-F(221, 220) < 1)
    check(2*ell > F(1, 2))
    check(F(1, 512)-F(1, 1024) > 0)
print("Wilson repeated faces:", checks, "exact checks")
