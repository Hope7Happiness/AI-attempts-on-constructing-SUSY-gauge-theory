"""Exact tests for the centered spatial polygon estimate. No continuum inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


# Quaternion group. The labels +/-1 are real and +/-2,+/-3,+/-4 are pure.
group = (1, -1, 2, -2, 3, -3, 4, -4)


def mul(a, b):
    i, j = abs(a), abs(b)
    s = 1 if a*b > 0 else -1
    if i == 1 or j == 1:
        return a*b
    if i == j:
        return -s
    return s*(9-i-j)*(1 if (j-i) % 3 == 1 else -1)


def inv(g):
    return g if abs(g) == 1 else -g


def chain(*word):
    v = 1
    for g in word:
        v = mul(v, g)
    return v


def centered(a, b, c):
    # The triangular cycle includes the inverse traversal of its final edge.
    return 8*int(chain(a, b, inv(c)) == -1)-1


def finite_haar():
    for a, b, c in product(group, repeat=3):
        check("retracing", chain(a, b, c, inv(c), inv(b), inv(a)) == 1)
        check("noncommuting order", mul(a, mul(b, c)) == mul(mul(a, b), c))
        for i in range(3):
            check("conditional Haar", sum(centered(*(a, b, c)[:i], g, *(a, b, c)[i+1:])
                                          for g in group) == 0)
        for g in group:
            check("internal rotation", centered(mul(a, g), mul(inv(g), b), c)
                  == centered(a, b, c))
        f = centered(a, b, c)
        prefix = chain(c, b)
        suffix = chain(a, c)
        changed = [chain(prefix, g, inv(prefix), a) for g in group]
        other = [chain(b, inv(suffix), g, suffix) for g in group]
        check("interior group action", set(changed) == set(other) == set(group))
        check("two differences", sum(f-centered(u, b, c)-centered(a, v, c)+centered(u, v, c)
                                      for u in changed for v in other) == 64*f)
    # All edge subsets of a 2 by 1 rectangular subdivision.
    edges = [((x, y), (x+1, y), 0) for x in range(2) for y in range(2)]
    edges += [((x, 0), (x, 1), 1) for x in range(3)]
    for bits in product(range(2), repeat=len(edges)):
        deg = Counter()
        axes = set()
        for bit, (u, v, axis) in zip(bits, edges):
            if bit:
                deg[u] += 1
                deg[v] += 1
                axes.add(axis)
        check("perpendicular support", not deg or min(deg.values()) == 1 or len(axes) == 2)


def incidence():
    rng = Random(2102705)
    for h in range(2, 10):
        points = list(product(range(h), repeat=3))
        labels = [(i, p) for i in (0, 1) for p in points]
        for t in range(240):
            d1, d2 = rng.randrange(h), rng.randrange(h)
            x0, y0 = rng.randrange(h), rng.randrange(h)
            n1, n2 = rng.randrange(1, h+1), rng.randrange(1, h+1)
            if t % 4 == 0:
                mask = {e for e in labels if e[1][2] == (d1, d2)[e[0]]}
            elif t % 4 == 1:
                mask = {e for e in labels if e[1][1-e[0]] == e[0]}
            else:
                mask = set(rng.sample(labels, rng.randrange(len(labels)+1)))
            q = len(mask)
            planes = Counter((z-(d1, d2)[axis]) % h for axis, (x, y, z) in mask)
            check("shifted sum", sum(planes.values()) == q)
            totals = Counter()
            for x, y, z in points:
                r = planes[z]
                v1 = sum((0, ((x+i) % h, (y+y0) % h, (z+d1) % h)) in mask for i in range(n1))
                v2 = sum((1, ((x+x0) % h, (y+i) % h, (z+d2) % h)) in mask for i in range(n2))
                totals[r, 0] += 1
                totals[r, 1] += v1
                totals[r, 2] += v2
                totals[r, 3] += v1*v2
            for r in set(planes.values()) | {0}:
                check("plane cost", r*totals[r, 0] <= q*h*h)
                check("single samples", totals[r, 1] <= q*n1 and totals[r, 2] <= q*n2)
                check("paired samples", totals[r, 3] <= q*r)
                # Directly normalize the counts over the full position box and intervals.
                v1, v2 = F(totals[r, 1], h**3*n1), F(totals[r, 2], h**3*n2)
                pair = F(totals[r, 3], h**3*n1*n2)
                check("two lengths", v1*v2 <= F(q*q, h**6) and pair <= F(q*r, h**3*n1*n2))
    for H in (1, 3, 9, 27):
        for width in range(8*H, 20*H):
            for start in range(H):
                lo = start+(width+3)//4
                hi = start+3*width//4
                count = hi//H - (lo+H-1)//H
                check("partition choices", count*H*4 >= width)


def exponents():
    for h in range(2, 37):
        for q in (h, 2*h, h*h, h**3, 3*h**3):
            for r in range(h, h*h+1, h):
                gamma = F(q, h**3)
                pair = F(q*r, h**5)
                check("first or nonfirst", (pair if r == h else pair*min(1, F(q, h*r)))
                      <= gamma*(gamma+F(1, h)))
                for p in (F(0), F(1, h), F(1, h*h), F(1)):
                    check("first moment", gamma*(gamma+F(1, h))*p <= 4*gamma*p)
        for L in (3, 9, 27, 81):
            N = L*h
            check("fixed side cap", F(N*N, h**3) == F(L*L, h))
            check("half closure", F(1, 2*N)+F(N-1, 2*N) == F(1, 2))
        for H in (1, 3, 9, 27):
            for u, v in product(range(-H, H+1), repeat=2):
                if 2*abs(u) < H and 2*abs(v) < H:
                    check("circle shift", (u-v) % H != 0 or u == v)


if __name__ == "__main__":
    finite_haar()
    incidence()
    exponents()
    for name, count in sorted(checks.items()):
        print(f"{name}: {count}")
    print(f"PASS {sum(checks.values())} exact assertions")
