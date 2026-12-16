"""Finite high-mark convolution, exceptional domination and dyadic weights."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def mul(a, b):
    data = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            data[i+j] += x*y
    return data


def coeff(S, d, weighted=True):
    result = [F(1)]
    for s in S:
        v = s*s
        chi = F(1, 1+256*v*v) if weighted else 1
        result = mul(result, [v, F(1, 9)*(1-v)*chi*int(s <= d)])
    return result


def polynomial():
    values = [F(0), F(1, 64), F(1, 5), F(1, 2), F(1)]
    for S in combinations_with_replacement(values, 6):
        full, sea = coeff(S, 1), coeff(S, 1, False)
        for j in range(7):
            test("positive sea", 0 <= full[j] <= sea[j])
            test("forced zeros", j >= S.count(0) or full[j] == 0)
        for d in values[1:]:
            low = coeff(S, d)
            high = [F(1)]
            for s in S:
                if s > d:
                    c = coeff([s], 1)
                    high = mul(high, [1, c[1]/c[0]])
            T = F(0) if len(high) == 1 else high[1]
            test("exact factorization", mul(low, high) == full+[0]*(len(high)-1))
            for j, t in enumerate(high):
                test("factorial", 0 <= t <= T**j/factorial(j))
            for j in range(7):
                U = sum(low[j-p]*T**p/factorial(p) for p in range(1, j+1))
                test("cut coefficient", 0 <= full[j]-low[j] <= U)
            for y in (F(1, 2), F(3)):
                for k in (0, 1, 3, 6):
                    a, b = (sum(y**i*X[i] for i in range(k+1))
                            for X in (full, low))
                    test("total cutoff", b <= a <= b*sum((T*y)**p/factorial(p)
                                                         for p in range(k+1)))


def series():
    for r, L in product((F(1, 4), F(1, 64)), range(1, 25)):
        infinite = L*L/(1-r) + 2*L*r/(1-r)**2 + r*(1+r)/(1-r)**3
        test("constant", infinite <= 3*L*L)
        out = 0
        for j in range(60):
            out += (L+j)**2*r**j
            test("positive tail", out < infinite)
    for log_beta, h in product(range(1, 28), range(1, 12)):
        beta = 2**log_beta
        N = F(2)**(3*log_beta)
        d6 = F(h**6*log_beta**2, N*N)
        u4 = F(log_beta**2, beta**2)
        test("threshold power", u4/(N**2*d6) == F(1, h**6*beta**2))
        for m in (1/N, 2/N, 5/N):
            test("pressure ratios", (m*m+m/beta)*beta*log_beta**2 ==
                 (beta*m*m+m)*log_beta**2)


if __name__ == "__main__":
    polynomial()
    series()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
