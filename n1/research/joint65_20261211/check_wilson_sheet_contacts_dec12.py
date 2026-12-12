#!/usr/bin/env python3
"""Finite Wilson sheet checks. Integers, rationals, and explicit exterior action."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from functools import lru_cache

counts = Counter()


def ok(name, test):
    if not test:
        raise AssertionError(name)
    counts[name] += 1


# Test a nondiagonal Gram matrix on the complete three-mode exterior algebra.
rows = ((2, 1, 0), (0, 2, 1), (1, 0, 2))
gram = [[sum(x*y for x, y in zip(r, s)) for s in rows] for r in rows]


def add(a, b, c=1):
    out = a.copy()
    for i, z in b.items():
        out[i] = out.get(i, 0)+c*z
    return {i: z for i, z in out.items() if z}


def row(letter, state):
    j, create = letter
    out = {}
    for i, val in enumerate(rows[j]):
        if not val:
            continue
        for bits, u in state.items():
            if ((bits >> i) & 1) != create:
                new = bits ^ (1 << i)
                sign = (-1)**bin(bits & ((1 << i)-1)).count("1")
                out[new] = out.get(new, 0)+u*sign*val
    return {i: z for i, z in out.items() if z}


@lru_cache(None)
def apply(word, bits):
    state = {bits: 1}
    for letter in reversed(word):
        state = row(letter, state)
    return state


def ordered(word, bits):
    # Simultaneous Grassmann sorting.
    perm = sum(x[1] > y[1] for i, x in enumerate(word) for y in word[i+1:])
    return add({}, apply(tuple(sorted(word, key=lambda w: w[1])), bits), (-1)**perm)


@lru_cache(None)
def contracted(word, bits):
    # Antinormal ordering expressed in ordinary ordered operator products.
    for i in range(len(word)-1):
        a, b = word[i:i+2]
        if a[1] > b[1]:
            left, right = word[:i], word[i+2:]
            # The antinormal product is alternating. First reduce ordinary
            # products by moving any remaining inversions through the list.
            return add({}, contracted(left+(b, a)+right, bits), -1)
    return apply(word, bits)


def tests():
    letters = tuple(product(range(3), range(2)))
    for a, b in product(letters, repeat=2):
        for bits in range(8):
            anti = add(apply((a, b), bits), apply((b, a), bits))
            expected = gram[a[0]][b[0]]*int(a[1] != b[1])
            ok("Gram", anti == ({bits: expected} if expected else {}))
    witness = 0
    for pair in product(letters, repeat=2):
        for x, y in product(range(3), repeat=2):
            word = (pair[0], (x, 1), (y, 0), pair[1])
            for bits in range(8):
                out = ordered(word, bits)
                ok("sorting", out == contracted(word, bits))
                # Remove the crossing of two adjacent rows in block order.
                b, c = word[1:3]
                swapped = (pair[0], c, b, pair[1])
                corrected = add(apply(word, bits), apply(pair, bits), -gram[x][y])
                ok("cross contraction", corrected == add({}, apply(swapped, bits), -1))
                split = ordered(word[2:], bits)
                joined = {}
                for state, val in split.items():
                    joined = add(joined, ordered(word[:2], state), val)
                witness += int(out != joined)
    ok("joint differs from split", witness > 0)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def kinetics():
    links = [tuple(F(x, 5) for x in a) for a in
             ((3, 4, 0, 0), (0, 0, 3, 4), (4, 0, -3, 0), (3, 0, 0, -4))]
    axes = [tuple(F(int(i == j), 2) for i in range(4)) for j in range(1, 4)]
    for u, v, (j, a), b in product(links, links, enumerate(axes, 1), axes):
        ok("opposite actions", mul(a, mul(u, b)) == mul(mul(a, u), b))
        du, dr = mul(a, u), mul(u, a)
        ok("outgoing future", 2*mul(v, inv(du))[0] == mul(v, inv(u))[j])
        ok("incoming future", 2*mul(inv(dr), v)[0] == mul(inv(u), v)[j])
        ok("outgoing past", -2*mul(du, inv(v))[0] == mul(u, inv(v))[j])
        ok("incoming past", -2*mul(inv(v), dr)[0] == mul(inv(v), u)[j])
        ok("single contact", 2*mul(v, inv(du))[j] == -mul(v, inv(u))[0])
    for d, e, p, q in product(range(-3, 4), repeat=4):
        # Fourier eigenvalues on the outside of two different derivatives.
        ok("move right", (d+p)*(e+q) == d*e+d*q+p*e+p*q)
        ok("move left", d*e == (d+p)*(e+q)-p*(e+q)-(d+p)*q+p*q)


def supports():
    # Exhaustive one-dimensional periodic neighborhoods with an exclusion
    # between each remaining singleton. Nonsingletons are kept with weight 1.
    for side, k in ((5, 4), (7, 4), (6, 5)):
        pairs = tuple(combinations(range(k), 2))
        for xs in product(range(side), repeat=k):
            close = {(i, j) for i, j in pairs
                     if (xs[i]-xs[j]) % side in (0, 1, side-1)}
            occupied = {i for edge in close for i in edge}
            singles = set(range(k))-occupied
            ok("private", all(i not in singles and j not in singles for i, j in close))
            # Only the two endpoint choices per selected close pair enter.
            total = 0
            for size in range(len(close)+1):
                for chosen in combinations(close, size):
                    total += (-1)**size
            ok("pair cancellation", total == int(not close))
            ok("common site", (len(occupied) != 1) and
               all(xs[i] != xs[j] for i in singles for j in range(k) if i != j))


tests()
kinetics()
supports()
print(dict(counts))
print("Total", sum(counts.values()))
