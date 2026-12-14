"""Integer diagnostics, with one denominator per quartet cleared in each product."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, prod

checks = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def polynomial(factors):
    a = [1]
    for f in factors:
        a = mul(a, f)
    return a


def coeff(a, i):
    return a[i] if 0 <= i < len(a) else 0


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


for V in (1, 2, 3):
    for v in combinations_with_replacement((0, 1, 2, 4), 3 * V):
        p = polynomial([(x, 4 - x) for x in v])
        a = polynomial([(1, 1)] * (3 * V) + [(x, 4) for x in v])
        sq = mul(a, a)
        pp = mul(p, p)
        for h, value in enumerate(sq):
            test("independent norms", value == sum(
                c * binomial(12 * V - i, h - i) for i, c in enumerate(pp)))
        test("four slots", sq[2] == comb(12 * V, 2) * p[0] ** 2 +
             2 * (12 * V - 1) * p[0] * p[1] + p[1] ** 2 + 2 * p[0] * p[2])
        test("cross term", 2 * p[0] * p[2] <= p[1] ** 2)
        if v.count(0) == 1:
            test("null vacuum", sq[1] == 0 and sq[2] == p[1] ** 2 > 0)
        for cut in (0, 1, 2):
            d = sum(x <= cut for x in v)
            ph = polynomial([(x, 0 if x <= cut else 4 - x) for x in v])
            ah = polynomial([(1, 1)] * (3 * V) +
                            [(x, 0 if x <= cut else 4) for x in v])
            sqh = mul(ah, ah)
            ell = [x - y for x, y in zip(p, ph)]
            for j in range(1, 3 * V + 1):
                test("high contact", ah[j] == sum(
                    ph[i] * binomial(6 * V - d - i, j - i) for i in range(j + 1)))
                diff = a[j] - ah[j]
                test("fourth degree cost", diff ** 2 <= sq[2 * j] - sqh[2 * j] <=
                     4 * j * (2 * j + 1) * a[j] * diff)
                test("central", p[j] ** 2 <= a[j] ** 2 <= sq[2 * j] <=
                     (2 * j + 1) * a[j] ** 2)
                test("missing term", ell[j] <= diff <= sum(
                    ell[i] * comb(6 * V - i, j - i) +
                    ph[i] * d * binomial(6 * V - i - 1, j - i - 1)
                    for i in range(j + 1)))
                for n in range(2 * j + 1):
                    test("one marked factor", (a[n] - ah[n]) * a[2 * j - n] <=
                         j * a[j] * diff)
                hard = sum(0 < x < 4 for x in v)
                if j <= hard:
                    for i in range(j):
                        for c in (p, ell):
                            test("bulk extension", comb(hard - i, j - i) * c[i] <=
                                 comb(j, i) * 255 ** (j - i) * c[j])

for V in range(2, 10):
    for h in (1, 2, 3, 7, 12, 13, 19, 24):
        for seed in range(18):
            # Squared boost W is the square of the integer u.
            u = [1 + (1 + (i + seed) % 3) * (i <= seed % V) for i in range(V)]
            k = min(h, 12 * sum(x > 1 for x in u))
            counts = [0] * V
            slots = sorted(range(24 * V), key=lambda i: ((i * (seed + 1)) % (24 * V), i))
            for slot in slots[:2 * h]:
                counts[(slot // 24 + seed) % V] += 1
            test("site capacity", max(counts) <= 24)
            norm = diff = 0
            for shift in range(V):
                factor = prod(u[(i + shift) % V] ** n for i, n in enumerate(counts))
                norm += factor ** 2
                diff += (factor - 1) ** 2
            test("translation", norm <= sum(x ** (4 * h) for x in u))
            test("increment", k * diff <= h * sum((x ** (2 * k) - 1) ** 2 for x in u))
            test("original power", diff <= sum((x ** (2 * h) - 1) ** 2 for x in u))

print(dict(checks))
print(sum(checks.values()), "exact assertions passed")
