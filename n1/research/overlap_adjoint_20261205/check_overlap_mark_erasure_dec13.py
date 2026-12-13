"""Exact finite tests for overlap_mark_erasure_dec13.md. Python 3 standard library."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod

checks = 0


def check(condition):
    global checks
    if not condition:
        raise AssertionError(checks + 1)
    checks += 1


def test(h2):
    labels = tuple(range(5))
    choices = {j: list(map(frozenset, combinations(labels, j))) for j in range(6)}
    laws = {}
    success = {}
    weighted = {}
    spectra = list(combinations_with_replacement((F(0), F(1, 10), F(1, 2), F(1)), 5))
    for u, v in enumerate(spectra):
        # Arbitrary positive gauge weights. No assumption on the unmarked law.
        mass = 1 + (u * 13) % 17
        den = [x + h2 * (1 - x) for x in v]
        w = [(1 - x) / y for x, y in zip(v, den)]
        d = [x / y for x, y in zip(v, den)]
        for i, x in enumerate(v):
            check((1 - x) * d[i] == x * w[i])
            check(0 <= d[i] <= min(1, x / h2))
            for a in (F(1, 4), F(1), F(2), F(5)):
                check(x < a * h2 or d[i] >= a / (1 + a))
        p = {s: mass * prod(1 - v[i] if i in s else v[i] for i in labels)
             for sets in choices.values() for s in sets}
        check(sum(p.values()) == mass)
        for j in range(6):
            for s in choices[j]:
                laws.setdefault(j, {})[u, s] = p[s]
        for j in range(5):
            for k in range(1, 6 - j):
                # Forward law uses only the larger-count distribution and choices.
                forward = dict.fromkeys(choices[j], F(0))
                for large in choices[j + k]:
                    for t in combinations(large, k):
                        s = large.difference(t)
                        forward[s] += p[large] * prod(d[i] for i in t) / comb(j + k, k)
                for s in choices[j]:
                    e = sum(prod(w[i] for i in t)
                            for t in combinations(set(labels) - s, k))
                    check(forward[s] * comb(j + k, k) == p[s] * e)
                    check(max(0, sum(w) - (j + k - 1) / h2) ** k
                          <= factorial(k) * e <= sum(w) ** k)
                    success.setdefault((j, k), {})[u, s] = forward[s]
                    weighted.setdefault((j, k), {})[u, s] = p[s] * factorial(k) * e
    # Normalize the joint distribution on gauges and remaining labels.
    for (j, k), law in success.items():
        base = laws[j]
        z = sum(base.values())
        big = sum(laws[j + k].values())
        norm = sum(law.values())
        b = norm / big
        check(0 < b <= 1)
        tilt = weighted[j, k]
        total = sum(tilt.values())
        check(factorial(j + k) * big * b == factorial(j) * total)
        check(all(law[key] / norm == tilt[key] / total for key in base))
        distance = sum(abs(law[key] / norm - base[key] / z) for key in base) / 2
        check(distance == sum(max(0, tilt[key] / total - base[key] / z)
                              for key in base))
        if j == 0 and k == 1:
            threshold = b / 2
            tail = sum(prob for (u, s), prob in laws[1].items()
                       if spectra[u][next(iter(s))] >= threshold * h2)
            check(tail >= threshold * big)


if __name__ == "__main__":
    for square in (F(1, 4), F(1, 25)):
        test(square)
    print(f"Mark erasure: {checks:,} exact checks passed")
