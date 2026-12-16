"""Exact tests for the two-energy window. No gauge integration."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

checks = Counter()


def verify(label, value):
    if not value:
        raise AssertionError(label)
    checks[label] += 1


def orientations():
    # v and X in multiples of 3 log(2). Thus all weights are rational.
    def f(v):
        return Q(2) ** (-v) / (1 + Q(2) ** (-3 * v))

    for v, w in product(range(-10, 11), repeat=2):
        a, b = f(v) * f(-w), f(-v) * f(w)
        verify("ratio", a == b * Q(2) ** (v - w))
        verify("diagonal", (a == b) == (v == w))
        verify("sign", (v - w) * (a - b) >= 0)
        for X in range(11):
            r, s = abs(v), abs(w)
            h, k = max(0, X - r), max(0, X - s)
            H = r + s + (min(r, s) if v * w > 0 else 0) + 3 * (h + k)
            den = (1 + Q(2) ** (-3 * r)) * (1 + Q(2) ** (-3 * s))
            verify("joint exponent", max(a, b) * den * 2 ** (H - 3 * h - 3 * k) == 1)
            verify("absolute kernel", abs(a - b) * 2 ** (H - 3 * h - 3 * k) <= 1)
            verify("parity", 8 ** h * (1 + 8 ** r) <= 2 * 8 ** X if r <= X else h == 0)
            verify("deviations", H >= 2 * X + abs(r - X) + abs(s - X))
            verify("same sign", v * w < 0 or H >= 3 * X)
            verify("lower radius", 2 * min(r, s) >= max(0, 4 * X - H))
            verify("upper radius", max(r, s) <= H - X)
            verify("inner leg", 2 * min(r, s) <= H)
            verify("Gram gain", 2 * H >= 5 * X or 2 * abs(v - w) >= 3 * X)


def median_test():
    points = (-7, -3, -2, 0, 4, 7, 10)
    for seed in range(81):
        m = {x: (seed * (i + 2) + 3 * i * i + 7) % 9 for i, x in enumerate(points)}
        total = sum(m.values())
        mid = next(x for x in points if 2 * sum(m[y] for y in points if y <= x) >= total)
        for d in range(1, 14):
            separated = sum(m[x] * m[y] for x, y in product(points, repeat=2)
                            if abs(x - y) > d)
            masses = [sum(m[x] for x in points if 2 * sign * (x - mid) > d)
                      for sign in (-1, 1)]
            sign = 1 if masses[1] >= masses[0] else -1
            other = sum(m[x] for x in points if sign * (x - mid) <= 0)
            verify("tail", 4 * max(masses) * total >= separated)
            verify("median", 2 * other >= total)
            verify("interval product", 8 * max(masses) * other >= separated)


def gram_test():
    # The list includes a zero energy, coincident energies, and vanishing full rows.
    for seed in range(32):
        N = 36
        rows = []
        for i, r in enumerate([Q(2, 3), Q(5, 6), Q(1), Q(1), Q(6, 5), Q(3, 2)]):
            z = [((i + seed * k) % 5 - 2) * ((i + seed) % 4) for k in (2, 5)]
            b = [(3 * i + seed * k) % 7 - 3 for k in (3, 5)]
            F, A = sum(c * c for c in z), sum(c * c for c in b)
            mixed = sum(c * d for c, d in zip(z, b))
            verify("polarization", mixed * mixed <= F * A)
            rows.append((r, N * (r - 1 / r) / 2, F, A, mixed,
                         r ** 24 / (1 + r ** N), r ** 12 / (1 + r ** N)))
        W = Q(0)
        for r, x, F, A, mixed, f, g in rows:
            for s, y, G, _, _, h, k in rows:
                W += (x - y) * (f * k - g * h) * F * G
        for j in (1, 2):
            for cut in (Q(1), Q(6, 5), Q(3, 2), Q(4)):
                cost = bound = left = right = Q(0)
                for r, x, F, A, mixed, f, g in rows:
                    for s, y, G, _, _, h, k in rows:
                        if max(r, 1 / r, s, 1 / s) > cut:
                            continue
                        K = f * k - g * h
                        verify("support", (K == 0) == (r == s))
                        if r == s:
                            continue
                        term = x * y ** (j - 1)
                        cost += abs(term * mixed * K) * G
                        bound += term ** 2 * A * G * K / (x - y)
                        left += A * G
                        right += (term * K) ** 2 * F * G
                verify("restricted Gram", cost * cost <= W * bound)
                verify("restricted product", cost * cost <= left * right)


def differences():
    for i, j, k in product(range(1, 14), range(1, 14), range(1, 14)):
        r = Q(i, j)
        verify("sinh", k * abs(r - 1 / r) <= abs(r ** k - r ** -k))
        verify("cosh", abs(r ** k - r ** -k) <= r ** k + r ** -k)
    for N in range(36, 210, 3):
        for inv in range(1, 46):
            a = 1 / Q(inv)
            k = min(N // 12, inv)
            t = N // 3
            verify("clocks", 4 <= t - k < t + k <= N // 2)
            verify("derivative factor", a * k <= 1 and 1 / Q(k) <= 2 * (a + Q(12, N)))
    for j in (1, 2):
        verify("loglog", Q(3, 2) * (4 + j) == 6 + Q(3, 2) * j)
        verify("Wronskian", 2 * j - (2 * j - 1) == 1)


if __name__ == "__main__":
    orientations()
    median_test()
    gram_test()
    differences()
    print(dict(checks))
    print("Wilson physical window:", sum(checks.values()), "exact checks passed")
