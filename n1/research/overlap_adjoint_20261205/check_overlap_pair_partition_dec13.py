"""Exact restricted skew exponentials and common lattice translations."""
from collections import Counter
from itertools import combinations, product
from math import factorial, prod

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


def add(forms):
    out = Counter()
    for f in forms:
        out.update(f)
    return {j: x for j, x in out.items() if x}


def wedge(forms):
    out = {0: 1}
    for a in forms:
        c = Counter()
        for i, u in out.items():
            for j, v in a.items():
                if not (i & j):
                    c[i | j] += u*v*(-1)**sum(
                        (j >> (k+1)).bit_count()
                        for k in range(i.bit_length()) if i >> k & 1)
        out = {j: x for j, x in c.items() if x}
    return out


def sq(a):
    return sum(z*z for z in a.values())


def weighted(a, w):
    return {i: z*prod(t for k, t in enumerate(w) if i >> k & 1)
            for i, z in a.items() if all(
                t or not (i >> k & 1) for k, t in enumerate(w))}


# Independent enumeration, including unfilled bins and both copies
# from a quartet. Each of the four pairs occupies disjoint unit axes.
for n in (2, 3, 4):
    base = range(4)
    ways = Counter()
    for f in product(range(n), repeat=4):
        for choice in combinations(base, n):
            ways[choice] += len({f[i] for i in choice}) == n
    for a in combinations(base, n):
        check("occupancy", ways[a] == factorial(n)*n**(4-n))

for seed in range(1, 4):
    # Integer Householder numerator rotates the low and high subspaces.
    y = [(i*i+seed*i+1) % 9-4 for i in range(8)]
    d = sum(i*i for i in y)
    cols = [{1 << j: d*(i == j)-2*y[i]*y[j] for j in range(8)}
            for i in range(8)]
    pairs = [wedge([cols[2*i], cols[2*i+1], {0: [2, 2, -3, -3][i]}])
             for i in range(4)]
    for i, j in product(range(4), repeat=2):
        check("orthogonal", sum(t*pairs[j].get(k, 0)
              for k, t in pairs[i].items()) == (i == j)*d**4*(4 if i < 2 else 9))
    for n in (2, 3, 4):
        for subset in ({0}, set(range(1, n+1)), {1, 2}, set(range(n+1))):
            g = add(wedge(pairs[i] for i in a) for a in combinations(range(4), n)
                    if sum(i < 2 for i in a) in subset)
            total, square = Counter(), 0
            for f in product(range(n), repeat=4):
                if len(set(f)) < n:
                    continue
                blocks = [[add(pairs[i] for i in range(4)
                               if f[i] == j and (i < 2) == low)
                           for low in (0, 1)] for j in range(n)]
                for pattern in product(range(2), repeat=n):
                    if sum(pattern) not in subset:
                        continue
                    parts = [b[i] for b, i in zip(blocks, pattern)]
                    if all(parts):
                        z = wedge(parts)
                        total.update(z)
                        term = prod(sq(p) for p in parts)
                        check("bin orthogonality", term == sq(z))
                        square += term
            copies = factorial(n)*n**(4-n)
            check("assigned", add([total]) == {i: t*copies for i, t in g.items()})
            check("assigned square", square == copies*sq(g))
            for k in range(10):
                w = [(i*i+seed+i*k) % 7-3 for i in range(8)] if k else [1]*8
                if k == 9:
                    w = [1, -1, 0, 0, 0, 0, 0, 0]
                shifted = [w[i:]+w[:i] for i in range(0, 8, 2)]
                mass = sum(t**(2*n) for t in w)
                costs = [sq(weighted(g, u)) for u in shifted]
                # A stronger squared test, using four times the square sum
                # to bound the square of the sum of the four norms.
                check("translated", 4*sum(costs)*factorial(n)
                      <= factorial(2*n)*n**n*mass**2*sq(g))
                for u in shifted:
                    z = add(wedge(weighted(pairs[i], u) for i in a)
                            for a in combinations(range(4), n)
                            if sum(i < 2 for i in a) in subset)
                    check("substitution", z == weighted(g, u))
                if n % 2 == 0:
                    for h in (add(pairs[:3]), add(pairs), pairs[0]):
                        check("moment", sum(sq(weighted(h, u))**(n//2)
                              for u in shifted) <= mass*sq(h)**(n//2))
            for parts in product((add(pairs), add(pairs[1:]), pairs[2]), repeat=n):
                check("ordered splits", sq(wedge(parts))*2**n
                      <= factorial(2*n)*prod(sq(a) for a in parts))
print("Overlap pair partition:", sum(counts.values()), "exact checks passed")
