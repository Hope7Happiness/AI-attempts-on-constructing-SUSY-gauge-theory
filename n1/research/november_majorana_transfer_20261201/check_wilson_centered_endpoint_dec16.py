"""Finite exact diagnostics for the chart, thermal mass trace and signed endpoint.

Run with python3 -I -B check_wilson_centered_endpoint_dec16.py.
These tests do not sample the gauge law or assert limiting estimates.
"""

from fractions import Fraction as F
from itertools import product

totals = {}


def verify(group, predicate):
    if not predicate:
        raise AssertionError(group)
    totals[group] = totals.get(group, 0) + 1


def budgets():
    alpha, delta = F(251, 450), F(1, 49)
    H, J, t, q = F(1, 8), F(1, 24), F(13, 125), F(2, 5)
    verify("chart", 11 * H - 1 == 3 * H)
    verify("chart", 10 * H - 1 == 2 * H)
    verify("chart", 7 * H < 1 and J < H)
    verify("chart", 2 * alpha - 1 < H and 3 * alpha / 2 < 1)
    verify("trace", J / 2 > delta and 4 * q > 1 + alpha + 2 * delta)
    verify("trace", t + delta < H and t > 2 * J + delta)
    verify("trace", t + delta < 2 * q and J * 3 / 2 < q)
    verify("trace", 2 * alpha < 4 * q and 1 + alpha + delta < 2)
    verify("trace", F(7, 5) > 1 + J / 2 and F(9, 5) > 1 + 3 * J / 2)
    verify("trace", F(3, 4) * J - J / 4 == 3 * J / 2 - J == J / 2)
    verify("pressure", F(4, 3) - F(221, 220) < 1)
    verify("pressure", F(4, 5) < F(221, 220) and F(5, 32) < F(1, 5))
    verify("pressure", 5 + delta - 9 * alpha == F(1, 2450))
    verify("pressure", 5 + F(1, 2000) - 9 * alpha < 0)
    verify("pressure", 2 * alpha - 1 > F(1, 9))
    for i in range(257):
        u = F(1, 2) + i * (alpha - F(1, 2)) / 256
        s = (2 * u - 1) / 4
        L = u + 3 * s
        verify("endpoint", s < F(1, 32) and 4 * s < 1 - u)
        verify("endpoint", 5 * s < F(1, 2) and s < u and 4 * u < 3)
        verify("endpoint", L < 1 and 4 * L - u - 2 - delta == 9 * u - 5 - delta < 0)


def path(displacement):
    return [axis if value > 0 else -axis
            for axis, value in enumerate(displacement, 1)
            for _ in range(abs(value))]


def move(point, step):
    return tuple(x + (int(step > 0) - int(step < 0)) * (i == abs(step))
                 for i, x in enumerate(point, 1))


def face_swaps(word):
    """Stable adjacent sorting by axis. Delete exact reversals."""
    sorted_steps = []
    swaps = 0
    for step in word:
        k = len(sorted_steps)
        while k and abs(sorted_steps[k - 1]) > abs(step):
            k -= 1
            swaps += 1
        if k and sorted_steps[k - 1] == -step:
            sorted_steps.pop(k - 1)
        else:
            sorted_steps.insert(k, step)
    return sorted_steps, swaps


def path_checks():
    axes = (-4, -3, -2, -1, 1, 2, 3, 4)
    for x in product(range(-2, 3), repeat=4):
        r = 1 + sum(map(abs, x))
        for offset in product(range(-1, 2), repeat=4):
            z = tuple(xx + a for xx, a in zip(x, offset))
            stem = path(z)
            short = path(tuple(-a for a in offset))
            direct, cost = face_swaps(stem + short)
            verify("two runs", direct == path(x) and cost <= 4 * (r + 3))
            for step in axes:
                if r > 3 and step not in (1, -4):
                    continue
                x1 = move(x, step)
                tail = path(tuple(a - b for a, b in zip(x1, z)))
                revised, cost = face_swaps(tail + [-step])
                verify("paired hops", revised == short and cost <= len(tail))
                merged, cost = face_swaps(stem + tail + [-step])
                verify("unpaired hops", merged == direct and cost <= 6 * (r + 9))


def matrix_product(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in zip(*b))
                 for row in a)


def rotate(axis, tangent):
    c = (1 - tangent**2) / (1 + tangent**2)
    s = 2 * tangent / (1 + tangent**2)
    return tuple(tuple(1 if i == j == axis else
                       0 if i == axis or j == axis else
                       c if i == j else s if (i - j) % 3 == 1 else -s
                       for j in range(3)) for i in range(3))


def real_color():
    mats = [matrix_product(rotate(i, F(k, 5)), rotate((i + 1) % 3, F(2, 7)))
            for i in range(3) for k in range(-8, 9)]
    for a, b in product(mats, repeat=2):
        tr = sum(x * y for u, v in zip(a, b) for x, y in zip(u, v))
        norm = sum((x - y)**2 for u, v in zip(a, b) for x, y in zip(u, v))
        verify("color trace", 2 * (tr - 3) == -norm)


def spectral():
    # Dyadic v=2^(-4j) keeps all quarter powers rational.
    for j in range(1, 15):
        h = F(1, 2 ** (4 * j))
        lo = sum(F(1, 2 ** (2 * i)) for i in range(j, 6 * j))
        hi = sum(F(2 ** (2 * i)) for i in range(j))
        verify("middle shift", lo + h * hi < 2 * F(1, 2 ** (2 * j)))
        verify("one residual", hi + F(2 ** (2 * j)) < 2 * F(2 ** (2 * j)))
        for i in range(6 * j):
            v = F(1, 2 ** (4 * i))
            z = h / 17
            difference2 = (h - z)**2 / ((v**2 + z**2) * (v**2 + h**2))
            verify("resolvent", difference2 <= min(4 / v**2, h**2 / v**4))


if __name__ == "__main__":
    budgets()
    path_checks()
    real_color()
    spectral()
    print(totals)
    print(f"{sum(totals.values())} exact finite checks passed")
