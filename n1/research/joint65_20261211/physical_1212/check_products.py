"""Exact finite tests of interpolation, forest multiplicities and reflected pairings."""
from itertools import combinations, product, permutations
from math import comb, prod, factorial
from fractions import Fraction as F


def simplex(d, w):
    if d == 1:
        yield from ((j,) for j in range(w + 1))
    else:
        for j in range(w + 1):
            for p in simplex(d - 1, w - j):
                yield (j,) + p


def choose(x, j):
    return F(prod(x - i for i in range(j)), factorial(j))


def newton(f, b, a, x):
    dif = sum((-1)**(sum(b)-sum(u)) * prod(comb(v, z) for v, z in zip(b, u))
              * f(tuple(a*y for y in u))
              for u in product(*(range(j + 1) for j in b)))
    return dif * prod(choose(z/a, v) for z, v in zip(x, b))


def poly(x):
    return (1 + sum((i+2)*v for i, v in enumerate(x)))**power


checks = 0
for dim, power in ((4, 4), (8, 3), (12, 2)):
    nodes = list(simplex(dim, power))
    assert len(nodes) == comb(dim+power, dim)
    for den in (3, 32, 96):
        a = F(1, den)
        for k in range(3):
            x = tuple(a*((j*7+k) % 9-4) for j in range(dim))
            assert sum(newton(poly, b, a, x) for b in nodes) == poly(x)
            checks += 1


# Each graph has distinct labelled edges, even for coincident endpoints.
edges = [(0, 1), (0, 1), (1, 2), (2, 3), (0, 2), (3, 4), (4, 1), (3, 0)]
full = (1 << len(edges))-1


def ends(mask):
    return {i for j, pair in enumerate(edges) if mask >> j & 1 for i in pair}


def parts(mask):
    out = []
    while mask:
        part = mask & -mask
        while True:
            new = sum((1 << j) for j, pair in enumerate(edges)
                      if mask >> j & 1 and set(pair) & ends(part))
            if new == part:
                break
            part = new
        out.append(part)
        mask ^= part
    return tuple(sorted(out))


connected = [m for m in range(1, full+1) if len(parts(m)) == 1]


def enumerate_families(start, used, chosen):
    yield chosen
    for k in range(start, len(connected)):
        m = connected[k]
        if used.isdisjoint(ends(m)):
            yield from enumerate_families(k+1, used | ends(m), chosen+(m,))


families = list(enumerate_families(0, set(), ()))
assert len(families) == full+1
for mask in range(full+1):
    assert families.count(parts(mask)) == 1
    checks += 1
for split in range(1, 2**5-1):
    left = {i for i in range(5) if split >> i & 1}
    right = set(range(5))-left
    internal = lambda f, side: all(ends(m) <= side for m in f)
    sep = {f for f in families if all(ends(m) <= left or ends(m) <= right for m in f)}
    assert sep == {tuple(sorted(x+y)) for x in families if internal(x, left)
                   for y in families if internal(y, right)}
    checks += 1


# Cross permutations of odd ends have determinant sign after left reversal.
for q in range(8):
    for match in permutations(range(q)):
        ordering = [j for i in range(q) for j in (q-i-1, q+match[i])]
        def sign(p):
            return (-1)**sum(a>b for a, b in combinations(p, 2))
        assert sign(ordering) == sign(match)
        checks += 1
print(checks, "exact interpolation, graph and reflection checks passed")
