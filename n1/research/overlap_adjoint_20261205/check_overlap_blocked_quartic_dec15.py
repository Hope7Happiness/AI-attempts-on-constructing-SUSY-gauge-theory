"""Finite ordered and saturated four-source tests. No inverse on a null field."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod

checks = Counter()


def verify(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def det4(rows):
    result = 0
    for cols in permutations(range(4)):
        inv = sum(a > b for j, a in enumerate(cols) for b in cols[j+1:])
        result += (-1)**inv * prod(row[col] for row, col in zip(rows, cols))
    return result


def pf4(B, order):
    a, b, c, d = order
    return B[a][b]*B[c][d]-B[a][c]*B[b][d]+B[a][d]*B[b][c]


def wedge_test():
    for seed in range(31):
        rows = [[(i*j+3*i+seed*(i+1)*(j+2)+j*j) % 11 - 5 for j in range(4)]
                for i in range(6)]
        def form(i, j, k):
            return rows[i][k]*rows[j][k+1]-rows[i][k+1]*rows[j][k]
        B = [[form(i, j, 0)+form(i, j, 2) for j in range(6)] for i in range(6)]
        D = [[(i-j)*(1+(i*j+seed) % 3) for j in range(6)] for i in range(6)]
        high = [[D[i][j]+B[i][j] for j in range(6)] for i in range(6)]
        low = [[D[i][j]-B[i][j] for j in range(6)] for i in range(6)]
        for p in list(permutations(range(4)))+[(0, 1, 1, 3), (3, 1, 5, 4), (4, 1, 5, 3)]:
            verify("saturated oriented determinant", pf4(B, p) == det4([rows[i] for i in p]))
            verify("two blocks", pf4(high, p)+pf4(low, p) == 2*(pf4(B, p)+pf4(D, p)))
            if len(set(p)) != 4:
                verify("coincidence", pf4(high, p) == pf4(low, p) == 0)


def saturation():
    for seed, n in product(range(25), range(3, 13)):
        # Each rotation of the first column is orthogonal. Four copies give a kernel frame.
        t = [Q((seed+3*i+i*i) % 7 - 2) for i in range(n)]
        denom = 1+sum(r*r for r in t)
        weights = [(1-sum(r*r for r in t))/denom] + [2*r/denom for r in t]
        count = len(weights)
        verify("unit", sum(x*x for x in weights) == 1)
        total = Q(0)
        for d in range(count):
            direct = sum(weights[i]**2*weights[(i+d) % count]**2 for i in range(count))
            verify("one translation", direct <= 1)
            total += direct
        verify("two translations", total == 1)
        for a in (1, 3, 9):
            V = count*a**4
            verify("single gain", Q(V, a*a*count) == a*a)
            verify("two gains", Q(V, a*a*count**2) == Q(a**6, V))
    for n, seed in product(range(1, 9), range(160)):
        vals = [Q((seed+3*i+i*i) % 13, 13) for i in range(n)]
        p0 = prod(vals)
        coeff = [(1-v)*prod(vals[:i]+vals[i+1:]) for i, v in enumerate(vals)]
        marked = sum(w for v, w in zip(vals, coeff) if v == 0)
        verify("exactly four", marked == (prod(v for v in vals if v) if vals.count(0) == 1 else 0))
        low = [i for i, v in enumerate(vals) if 0 < v <= Q(1, 2)]
        tr = sum(1/vals[i] for i in low)
        verify("erasure", p0*tr == sum(coeff[i]/(1-vals[i]) for i in low))
        verify("positive cost", p0*tr <= 2*sum(coeff[i] for i in low))


def translated():
    for offset, n, seed in product(range(1, 5), range(1, 14), range(12)):
        f = [((i+seed)**2+offset) % 11 - 4 for i in range(n)]
        g = [(i*i+4*i+seed*offset) % 13 - 4 for i in range(n)]
        weights = [Q(1+i+offset, i+2) for i in range(n)]
        verify("same grid", sum(f[i]*g[(i+d) % n] for i, d in product(range(n), repeat=2))
               == sum(f)*sum(g))
        verify("same grid absolute", sum(abs(f[i]*g[(i+d) % n]) for i, d in product(range(n), repeat=2))
               == sum(map(abs, f))*sum(map(abs, g)))
        verify("low trace", sum(weights)**2 <= n*sum(v*v for v in weights))
        verify("class mean", sum(map(abs, f))**2 <= n*max(map(abs, f))*sum(map(abs, f)))
        matrix = [[(i-j)*(1+(seed+offset*i*j) % 5) for j in range(n)] for i in range(n)]
        all_sq = sum(x*x for row in matrix for x in row)
        verify("exchange", sum(abs(matrix[i][(i+d) % n]*matrix[(i+d) % n][i])
                               for i, d in product(range(n), repeat=2)) == all_sq)


def powers():
    for a, k, root in product([1, 3, 9, 27], range(2, 14), range(13)):
        u = Q(1, a*k)
        tau = u/k
        q = u*u/tau
        amplitude = Q(root, k)
        e = (a*u)**2+a**3*u*u*(q+amplitude)
        V = (32*a*k)**4
        verify("mixed cost", a**3*u*u*amplitude <= a*a*(q*q+amplitude**2)/2)
        verify("cut cost", (a*u)**4/(a*tau)**2 == (a*q)**2)
        verify("high exchange", Q(a**6, V) <= e)
        verify("low exchange", Q(a**6, V)*amplitude**2 <= e*e)
        verify("low product", a**6*u**4*amplitude**2 <= e*e)
        verify("direct product", (1+a**3*u**4/tau)*e <= e+e*e)
    verify("exception exponents", Q(221, 220) > 1+Q(1, 440))


if __name__ == "__main__":
    wedge_test()
    saturation()
    translated()
    powers()
    print(dict(checks))
    print("Overlap blocked quartic:", sum(checks.values()), "exact checks passed")
