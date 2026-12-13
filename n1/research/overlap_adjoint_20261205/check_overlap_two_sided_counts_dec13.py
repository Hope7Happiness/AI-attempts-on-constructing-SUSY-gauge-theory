"""Exact diagnostics for the massive inverse-square and two-mass mark tests.

OpenAI Codex GPT-6 /root/overlap under Li Botao. Finite algebra only.
"""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

checks = {}


def check(label, result):
    if not result:
        raise AssertionError(label)
    checks[label] = checks.get(label, 0) + 1


def transpose(a):
    return tuple(zip(*a))


def multiply(a, *matrices):
    for b in matrices:
        cols = transpose(b)
        a = tuple(tuple(sum(v*w for v, w in zip(row, col))
                        for col in cols) for row in a)
    return a


def diff(a, b):
    return tuple(tuple(v-w for v, w in zip(row, col)) for row, col in zip(a, b))


def trace(a):
    return a[0][0]+a[1][1]


def hs2(a):
    return sum(x*x for row in a for x in row)


def inverse(a):
    (a11, a12), (a21, a22) = a
    d = a11*a22-a12*a21
    return ((F(a22, d), F(-a12, d)), (F(-a21, d), F(a11, d)))


def matrices():
    unit = ((1, 0), (0, 1))
    for i, j, k in product(range(1, 7), repeat=3):
        a = ((F(i, 10), F(j, 20)), (F(j, 20), F(-k, 10)))
        af = ((F(-j, 12), F(k, 20)), (F(k, 20), F(i, 10)))
        aminus = inverse(a)
        b = multiply(a, a)
        g = inverse(multiply(af, af))
        q = ((1, 0), (0, F(k-1, 6)))
        short = ((1, 0), (0, F(i, 8)))
        long = ((1, 0), (0, F(3, 4)+F(j, 24)))
        y = multiply(q, short, g)
        trial = multiply(q, long, inverse(af))
        residual = diff(multiply(a, trial), unit)
        error = diff(aminus, multiply(a, y))
        action = 2*trace(y)-trace(multiply(transpose(y), b, y))
        check("square", trace(inverse(b)) == action+hs2(error))
        check("square", hs2(diff(aminus, trial)) == hs2(multiply(aminus, residual)))
        check("square", hs2(error) <= 2*hs2(diff(aminus, trial))
              + 2*hs2(diff(trial, multiply(a, y))))
        hop = multiply(diff(multiply(a, q), multiply(q, af)), short, g)
        comm = multiply(q, diff(multiply(af, short), multiply(short, af)), g)
        last = multiply(q, diff(short, long), inverse(af))
        check("residual", diff(diff(diff(multiply(a, y), trial), hop), comm) == last)


def count_test():
    grid = (F(0), F(1, 11), F(1, 4), F(1, 2))
    for j in range(1, 9):
        for values in combinations_with_replacement(grid, j):
            # Paired independent marks have exact integer mean j.
            row = [F(1)]
            for a in values:
                for r in (a, 1-a):
                    row = [v*(1-r)+w*r for v, w in zip(row+[0], [0]+row)]
            check("mean", sum(row) == 1 and sum(k*p for k, p in enumerate(row)) == j)
            check("mean", sum((k-j)**2*p for k, p in enumerate(row)) <= j)
            check("mean", all(row[k]**2 >= row[k-1]*row[k+1] for k in range(1, 2*j)))
            check("mean", 81*j*row[j]**2 >= 1)


def terms(values, selected):
    return prod((1-v if i in selected else v) for i, v in enumerate(values))


def erasure():
    grid = (F(0), F(1, 37), F(1, 3), F(4, 5), F(1))
    n = 4
    for values in combinations_with_replacement(grid, n):
        for q in [F(1, 19), F(1, 3)]:
            w, d = [], []
            for v in values:
                x = q*q*(1-v)
                w.append(2*(1-v)/(v+x)-(1-v)/(v+2*x))
                first = v/(v+x)
                d.append(2*first-v/(v+2*x))
                check("accept", first <= d[-1] <= min(1, 2*first))
                check("accept", 1-d[-1] == 2*x*x/((v+x)*(v+2*x)))
                check("accept", (1-v)*d[-1] == v*w[-1] and 0 <= w[-1] <= 2/(q*q))
                check("accept", v >= q*q*d[-1]/2)
                if v:
                    a = (1-v)/v
                    check("accept", 0 <= a-w[-1] <= min(a, 2*q**4*a**3))
            for j in range(n):
                for k in range(1, n-j+1):
                    # Directly enumerate success, including zero-weight inputs.
                    direct = {s: F(0) for s in combinations(range(n), j)}
                    for selected in combinations(range(n), j+k):
                        weight = terms(values, selected)/comb(j+k, k)
                        for deleted in combinations(selected, k):
                            kept = tuple(i for i in selected if i not in deleted)
                            direct[kept] += weight*prod(d[i] for i in deleted)
                    for kept, measure in direct.items():
                        symmetric = sum(prod(w[i] for i in extras) for extras in
                                        combinations([i for i in range(n) if i not in kept], k))
                        check("erasure", measure*comb(j+k, k) == terms(values, kept)*symmetric)
                    check("erasure", sum(direct.values()) <= sum(
                        terms(values, selected) for selected in combinations(range(n), j+k)))


def shells():
    for i in range(1, 36):
        q = F(1, 2**i)
        # Positive-gap lists saturating a cumulative squared-error budget.
        for j in range(i+4):
            m = F(1, 2**j)
            for stride in (1, 2, 3):
                data = []
                total = F(0)
                for s in range(0, i+1, stride):
                    v = q*2**s
                    if v < m:
                        continue
                    weight = q*q*v*v-total
                    total += weight
                    data.append((v, weight))
                check("bands", all(sum(w for u, w in data if u <= v) <= q*q*v*v
                                   for v, _ in data))
                check("bands", sum(w/(v*v) for v, w in data if v > q) <= i*q*q)
                check("bands", sum(w/(v*v) for v, w in data) <= i*q*q+q**4/m**2)


if __name__ == "__main__":
    matrices()
    count_test()
    erasure()
    shells()
    print(checks)
    print(sum(checks.values()), "exact two-sided checks passed")
