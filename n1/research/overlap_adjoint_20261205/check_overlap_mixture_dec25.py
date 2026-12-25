"""Exact finite check for overlap_separate_reading_dec25.md, section 3.

Mixture of two Gaussian laws with opposite same-chirality covariance. It
tests the logical scope of a Wick violation. It is not a gauge calculation.
"""
import itertools
from fractions import Fraction as F

EPS = ((0, 1), (-1, 0))
DIST = [[F(1), F(1, 2), F(1, 3)], [F(1, 2), F(1), F(1, 2)],
        [F(1, 3), F(1, 2), F(1)]]


def pfaffian(a):
    a = [row[:] for row in a]
    n, value = len(a), F(1)
    if n % 2:
        return F(0)
    for k in range(0, n, 2):
        pivot = next((j for j in range(k + 1, n) if a[k][j]), None)
        if pivot is None:
            return F(0)
        if pivot != k + 1:
            a[k + 1], a[pivot] = a[pivot], a[k + 1]
            for row in a:
                row[k + 1], row[pivot] = row[pivot], row[k + 1]
            value = -value
        p = a[k][k + 1]
        value *= p
        for i in range(k + 2, n):
            for j in range(k + 2, n):
                a[i][j] += (a[i][k] * a[k + 1][j] - a[i][k + 1] * a[k][j]) / p
    return value


def expand(a):
    """Recursive Pfaffian along the first row, for comparison."""
    if not a:
        return F(1)
    value = F(0)
    for j in range(1, len(a)):
        keep = [k for k in range(1, len(a)) if k != j]
        value += (-1) ** (j - 1) * a[0][j] * expand(
            [[a[p][q] for q in keep] for p in keep])
    return value


def covariance(mass, slots):
    return [[mass * EPS[s][t] * DIST[x][y] * (c == d)
             for y, d, t in slots] for x, c, s in slots]


def moment(mass, places):
    """Product of lambda_1 lambda_2 over the listed (site, color) places."""
    slots = [(x, c, s) for x, c in places for s in (0, 1)]
    return pfaffian(covariance(mass, slots))


def main():
    count, m = 0, F(1, 5)
    mean = lambda places: (moment(m, places) + moment(-m, places)) / 2
    for colors in (1, 3):
        slots = list(itertools.product(range(3), range(colors), (0, 1)))
        plus, minus = covariance(m, slots), covariance(-m, slots)
        for i, j in itertools.product(range(len(slots)), repeat=2):
            assert plus[i][j] == -plus[j][i]
            assert plus[i][j] + minus[i][j] == 0
            count += 1
        for x, c in itertools.product(range(3), range(colors)):
            assert moment(m, [(x, c)]) == m and mean([(x, c)]) == 0
            count += 1
    for x, y in ((0, 1), (0, 2), (1, 2)):
        assert mean([(x, 0), (y, 0)]) == m**2 * (1 - DIST[x][y] ** 2) != 0
        # Four pairs of one chirality: total surplus eight, three colors.
        total = sum(mean([(x, c) for c in a] + [(y, d) for d in b])
                    for a in itertools.combinations(range(3), 2)
                    for b in itertools.combinations(range(3), 2))
        assert total > 0
        count += 2
    for places in ([(0, 0), (1, 0)], [(0, 0), (1, 1), (2, 0)],
                   [(0, 0), (0, 1), (1, 0), (2, 1)]):
        slots = [(x, c, s) for x, c in places for s in (0, 1)]
        matrix = covariance(m, slots)
        assert pfaffian(matrix) == expand(matrix)
        count += 1
    print(f"PASS exact mixture example only: {count} identities")


if __name__ == "__main__":
    main()
