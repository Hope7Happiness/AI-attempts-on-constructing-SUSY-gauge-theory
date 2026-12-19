"""Finite algebra used in conditional energy and predictive information bounds."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

checks = 0


def verify(condition):
    global checks
    if not condition:
        raise AssertionError(checks)
    checks += 1


# Rank/diagonal of the periodic curl projection on a four-axis grid of
# fourth roots, via exact squared symbols. Only the zero mode is omitted.
axes = range(4)
diagonal = dict.fromkeys(combinations(axes, 2), Q())
for k in product(range(4), repeat=4):
    d2 = [(0, 2, 4, 2)[i] for i in k]
    norm = sum(d2)
    if not norm:
        continue
    trace = 0
    for i, j in diagonal:
        value = Q(d2[i]+d2[j], norm)
        diagonal[i, j] += value
        trace += value
    verify(trace == 3)
for value in diagonal.values():
    verify(value == Q(4**4-1, 2))

# The min and square estimates before conditional Jensen. The actual
# logarithmic threshold need only satisfy L >= 1 here.
for beta, L in product([1, 2, 32, 113, 301, 997], [1, 3, 11, 18, 75]):
    for y in [0, Q(3, 4), 1, beta, 2*beta, L, 2*L, 2*L+1]:
        if y > 2*beta:
            continue
        b = y-Q(3, 4)
        t = max(-1, min(1, b))
        verify(t*b == min(b*b, abs(b)))
        verify(t*t <= t*b)
        verify(b*b <= 2*L*t*b+4*beta*max(0, y-L))

# J is sampled on U. A two-stage observation uses independent noise
# given U, with full posterior enumeration and the tower projection.
for weights in product((1, 2, 5), repeat=3):
    for noise in (Q(0), Q(1, 10), Q(3, 5), Q(1)):
        for count in product((Q(0), Q(1, 3), Q(1)), repeat=3):
            law = {}
            for k, j, i, h in product(range(3), range(2), range(2), range(2)):
                p = (count[k], noise if k == 2 else 1-noise,
                     noise if k == 1 else 1-noise)
                w = Q(weights[k], sum(weights))
                law[k, j, i, h] = w*prod(a if x else 1-a
                                          for a, x in zip(p, (j, i, h)))
            verify(sum(law.values()) == 1)
            costs = []
            for n in (1, 2, 3):
                mass, numerator = {}, {}
                for key, w in law.items():
                    subset = key[1:n+1]
                    mass[subset] = mass.get(subset, 0)+w
                    numerator[subset] = (numerator.get(subset, 0)
                                         + w*(key[0]**2-Q(3, 4)))
                costs.append(sum(numerator[a]**2/v
                                 for a, v in mass.items() if v))
            verify(costs[0] <= costs[1] <= costs[2])

# Apply the information budget to the improved time threshold in powers
# of beta and V. z^8=beta^(103/50-delta)/V there.
for i in range(1, 200):
    delta = Q(i, 100)
    power = Q(103, 50)-delta
    verify(power-Q(103, 50) == -delta)
    verify(1-Q(10, 8) == -Q(1, 4))
    verify(power*Q(10, 8)+delta < 3)
verify(Q(1, 8) > Q(3, 50))
print(f"{checks:,} exact assertions passed")
