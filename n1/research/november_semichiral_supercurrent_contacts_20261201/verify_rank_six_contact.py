"""Exact eight-generator contact control for #283, with a genuine zero vacuum."""
from fractions import Fraction as Q
from math import factorial

TOP = tuple(range(8))
PAIRS = ((0, 1, 1), (2, 3, -1), (4, 5, 1), (6, 7, -1))


def add(a, b, scale=1):
    c = a.copy()
    for i, x in b.items():
        c[i] = c.get(i, 0) + scale * x
    return {i: x for i, x in c.items() if x}


def mul(a, b):
    c = {}
    for i, x in a.items():
        for j, y in b.items():
            if set(i) & set(j):
                continue
            k = tuple(sorted(i + j))
            sign = (-1)**sum(p > q for p in i for q in j)
            c[k] = c.get(k, 0) + x*y*sign
    return {i: x for i, x in c.items() if x}


def left_derivative(a, mode):
    return {i[:k] + i[k+1:]: x*(-1)**k for i, x in a.items()
            for k, p in enumerate(i) if p == mode}


for t, expected_rank, vacuum, expected_contact in (
    (Q(0), 6, Q(0), Q(9, 16)),
    (Q(1, 5), 8, Q(9, 80), Q(9, 20)),
):
    d = (t, t, Q(1), Q(1), Q(3, 4), Q(3, 4), Q(3, 4), Q(3, 4))
    assert sum(x != 0 for x in d) == expected_rank
    assert all(d[i] == d[j] for i, j, _ in PAIRS)
    # C restricted to each pair is [[0, c], [-c, 0]], C^-1 = -C.
    action = {(i, j): c*d[i] for i, j, c in PAIRS}
    power = weight = {(): 1}
    for n in range(1, 5):
        power = mul(power, action)
        weight = add(weight, power, Q((-1)**n, factorial(n)))
    assert weight.get(TOP, 0) == vacuum
    coincident = {(2,): 1, (0, 1, 2): 1}
    separated = {(4,): 1, (5, 6, 7): Q(2, 3)}
    for phi, want in ((coincident, expected_contact), (separated, Q(0))):
        lhs = mul(weight, mul({(3,): d[3]}, phi)).get(TOP, 0)
        rhs = -mul(weight, left_derivative(phi, 2)).get(TOP, 0)
        assert lhs == rhs == want, (t, lhs, rhs, want)
    print(f"rank={expected_rank}; vacuum={vacuum}; coincident={expected_contact}; separated=0")
