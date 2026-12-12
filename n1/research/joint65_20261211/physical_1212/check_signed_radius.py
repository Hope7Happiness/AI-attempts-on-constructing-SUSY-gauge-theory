"""Signed Pfaffian mixtures, with singular sectors, for signed_radius.md §1."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod
from collections import Counter

counts = Counter()


def check(name, valid):
    if not valid:
        raise AssertionError(name)
    counts[name] += 1


def clip(s, u):
    return prod(max(x, u) for x in s)


# The laws have three configurations. A skew block has the indicated
# singular value and reversing one block reverses the Pfaffian orientation.
pivot = (F(1, 2), F(1), F(1))
spectra = tuple(combinations_with_replacement(
    (F(0), F(1, 20), F(1, 3), F(1)), 3))
for s, t, signs, u in product(spectra, spectra, ((1, -1), (-1, 1), (-1, -1)),
                              (F(1, 8), F(1, 2))):
    rows = (pivot, s, t)
    weights = (F(1), F(3, 4), F(2, 3))
    p = [sgn*prod(row) for row, sgn in zip(rows, (1,)+signs)]
    Z = sum(w*x for w, x in zip(weights, p))
    if Z <= 0:
        continue
    integral = lambda h: sum(w*clip(row, h) for w, row in zip(weights, rows))
    B = integral(u)/Z
    v = u/(4*B)
    good = sum(w*clip(row, v) for w, x, row in zip(weights, p, rows)
               if x > 0 and row[0] > v)
    bad = sum(w*clip(row, v) for w, row in zip(weights, rows) if row[0] <= v)
    check("spectral bad part", 4*bad <= Z)
    check("signed good margin", 2*good/integral(v)-1 >= 1/(2*B))
    check("reverse bound", 2*good-integral(v) <= Z)
    check("exterior maximum", all(clip(row, v) == max(
        v**k * prod(row[k:]) for k in range(4)) for row in rows))
    if 0 in p:
        check("zero-density terms retained", integral(v) > sum(
            w*abs(x) for w, x in zip(weights, p)))
    if min(p) < 0:
        check("strict signed loss", integral(v) > Z)

print(sum(counts.values()), "checks passed", dict(counts))
