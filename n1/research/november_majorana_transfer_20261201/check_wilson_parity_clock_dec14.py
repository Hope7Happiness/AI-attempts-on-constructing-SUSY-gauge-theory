"""Finite rational diagnostics for the conditional trace and the physical clock."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def match(ids):
    if not ids:
        yield ()
        return
    for k in range(1, len(ids)):
        for m in match(ids[1:k] + ids[k + 1:]):
            yield ((ids[0], ids[k]),) + m


for n in range(36, 603, 3):
    t, s, u = n // 3, n // 6, n // 12
    test("far exponent", 96 * (t - 1) >= 24 * n)
    test("surface cost", (2 * (n // 8)) ** 3 * 125 >= n ** 3)
    for v in (t, n - t):
        for w in (v, v - u, v + u):
            test("two clocks", 1 <= 12 * F(w - s, n - s) <= 12)
    for j in (1, 2, 3):
        r = F(n, n + j)
        test("derivative cost", n * (1 / r - r) <= 32 * (r ** u + r ** -u))
    for scale in (1, 3, 7):
        # Exact cube of the parity alternative in (1) at both sides of (2).
        mass = F(scale, n ** 4)
        log_weight = F(n.bit_length())
        for odds in (F(1, 2), F(1), F(3, 2)):
            p2 = odds * F(1, n ** 24) / log_weight ** 3 / mass ** 4
            cube = log_weight ** 3 * mass ** 4 * p2 / n ** 3
            test("necessary power", (cube >= F(1, n ** 27)) == (odds >= 1))

for n, seed in product(range(36, 88, 3), range(8)):
    t = n // 3
    values = [F(n - (i * i + seed * i + seed) % 13, n) for i in range(6)]
    z = sum(x ** n for x in values)
    w = [x ** n / z for x in values]
    p = sum(w[1::2])
    entries = {(i, j): F(((7 * i + 3 * j + seed) % 11 - 5) ** 2, 150)
               for i, j in product(range(6), repeat=2) if (i + j) % 2}
    test("odd endpoints", sum((w[i] if i % 2 else w[j]) * a
                              for (i, j), a in entries.items()) <= p)
    for window in (F(0), F(1, 30), F(1, 10), F(1)):
        sub = [(i, j, a) for (i, j), a in entries.items()
               if max(values[i], values[j]) <= (1 + window) * min(values[i], values[j])]
        mass = sum((w[i] + w[j]) * a for i, j, a in sub)
        total, slope = 0, 0
        for parity in (0, 1):
            sector = [(i, j, a) for i, j, a in sub if i % 2 == parity]
            f = lambda l: sum(w[i] * (values[j] / values[i]) ** l * a
                              for i, j, a in sector)
            h = f(t)
            total += h
            slope += (f(t - 1) - f(t + 1)) / 2
            test("thermal Holder", h ** 3 <= f(0) ** 2 * f(n))
            test("restricted sector", h ** 3 <= mass ** 2 * p)
        test("both sectors", total ** 3 <= 8 * mass ** 2 * p)
        test("derivative band", abs(slope) <= window * total)
        adj = [0, 0]
        for i, j, a in sub:
            if i % 2:
                i, j, a, sign, l = j, i, a, -1, n - t
            else:
                sign, l = 1, t
            r = values[j] / values[i]
            adj[0] += w[i] * r ** l * a
            adj[1] += sign * w[i] * r ** l * a * (1 / r - r) / 2
        test("adjoint return", adj == [total, slope])

for h in range(1, 5):
    for cuts in product((0, 1), repeat=2 * h - 1):
        group = [0]
        for bit in cuts:
            group.append(group[-1] + bit)
        odd = {j for j, m in Counter(group).items() if m % 2}
        for pairs in match(tuple(range(2 * h))):
            out = sum(group[i] != group[j] and
                      (group[i] in odd or group[j] in odd) for i, j in pairs)
            test("odd groups", 2 * out >= len(odd))

print(dict(checks))
print(sum(checks.values()), "exact assertions passed")
