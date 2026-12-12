"""Exact finite checks for wilson_band.md. No floating-point sampling."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from random import Random

import sympy as sp

checks = Counter()


def verify(label, predicate):
    if not predicate:
        raise AssertionError(label)
    checks[label] += 1


def pf(entry, ids):
    if not ids:
        return 1
    return sum((-1)**(j+1) * entry(ids[0], ids[j]) *
               pf(entry, ids[1:j] + ids[j+1:]) for j in range(1, len(ids)))


def vacuum(factors):
    """Apply explicit creator/annihilator sign matrices from right to left."""
    state = Counter({0: 1})
    for left, right in reversed(factors):
        changed = Counter()
        for bits, weight in state.items():
            for i in range(len(left)):
                bit = 1 << i
                sign = (-1)**((bits & (bit-1)).bit_count())
                factor = left[i] if bits & bit else right[i]
                changed[bits ^ bit] += weight * sign * factor
        state = changed
    return state[0]


rng = Random(20261212)
for r in range(1, 6):
    for k in range(1, 6):
        for trial in range(4):
            rows = [tuple(tuple(rng.randint(-4, 4) for _ in range(r))
                          for _ in range(2)) for _ in range(2*k)]
            value = pf(lambda i, j: sum(a*b for a, b in zip(rows[i][0], rows[j][1])),
                       tuple(range(2*k)))
            verify("ordered CAR", vacuum(rows) == value)


@cache
def exponents(levels):
    if not levels:
        return (0,)
    return tuple(levels[0]-levels[j]+e for j in range(1, len(levels))
                 for e in exponents(levels[1:j]+levels[j+1:]))


for d in [1, 2, 5, 9]:
    for first, last in product((1, 3, 5), repeat=2):
        for ell in range(3):
            if first + last + 2*ell > 10:
                continue
            for masses in product(range(d+1), repeat=ell):
                levels = tuple(sorted([d]*first+[0]*last+list(masses)*2, reverse=True))
                powers = exponents(levels)
                verify("all crossings", min(powers) >= d)
                verify("parity", all((j-d) % 2 == 0 for j in powers))


def direct(K, selected):
    if len(set(selected)) != len(selected):
        return 0
    rest = tuple(i for i in range(K.rows) if i not in selected)
    perm = selected + rest
    sign = (-1)**sum(a > b for a, b in combinations(perm, 2))
    return sign * pf(lambda i, j: K[i, j], rest)


def sublists(values):
    for n in range(len(values)+1):
        yield from combinations(values, n)


# The skew precision in the exponent is K = -C D. Restore a mass decrease
# by multiplying by each even bilinear. Include singular target matrices.
dim = 8
ids = tuple(range(dim))
mass_pairs = tuple(range(dim//2))
for rank in (0, 2, 6, 8):
    base = sp.zeros(dim)
    for i in range(0, rank, 2):
        base[i, i+1], base[i+1, i] = i+1, -i-1
    mix = sp.eye(dim) + sp.Matrix(dim, dim, lambda i, j:
                                  rng.randint(-2, 2) if i > j else 0)
    target = mix.T * base * mix
    verify("rank", target.rank() == rank)
    lift = target.copy()
    mass = [sp.Rational((-1)**l, 101+l) for l in mass_pairs]
    for l in mass_pairs:
        lift[2*l, 2*l+1] -= mass[l]
        lift[2*l+1, 2*l] += mass[l]
    lifted_vacuum = direct(lift, ())
    verify("invertible lift", lifted_vacuum != 0)
    covariance = -lift.inv()

    @cache
    def coefficient(selected):
        if len(set(selected)) != len(selected):
            return 0
        return lifted_vacuum * pf(lambda i, j: covariance[i, j], selected)

    for ext in sublists(ids):
        if len(ext) % 2:
            continue
        total = 0
        for marked in sublists(mass_pairs):
            joint = ext + tuple(i for l in marked for i in (2*l, 2*l+1))
            total += sp.prod(mass[l] for l in marked)*coefficient(joint)
        verify("full mass expansion", total == direct(target, ext))

print(sum(checks.values()), "checks passed", dict(checks))

