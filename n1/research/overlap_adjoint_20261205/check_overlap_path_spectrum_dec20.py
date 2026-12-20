"""Exact spectral leakage and copy-count checks for overlap_path_spectrum_dec20."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def separation():
    for u in (F(1, 7), F(1, 2), F(3, 4), F(1)):
        for v, w in product(range(-10, 11), repeat=2):
            x = F(v, 10)
            y = F(w, 10)
            for a, b in ((x, (1+u+abs(y))*(-1 if w < 0 else 1)),
                         (1+abs(x), (1-u)*y)):
                # t=1 in the rescaled spectral variables.
                xr, xi = a/(a*a+1), F(1)/(a*a+1)
                yr, yi = b/(b*b+1), F(1)/(b*b+1)
                dist = (xr-yr)**2+(xi-yi)**2
                check("distance", dist == (a-b)**2/((1+a*a)*(1+b*b)))
                check("gap", dist >= u*u/10)


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in transpose(b)) for row in a)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def sub(a, b):
    return tuple(tuple(x-y for x, y in zip(u, v)) for u, v in zip(a, b))


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def copies():
    for n, m in product((4, 6), (1, 2, 4)):
        # The two scalar modes have |component|^2=1/n and are mutually orthogonal.
        g = tuple(tuple(F(1+(-1)**(i+j), n) for j in range(n)) for i in range(n))
        e = tuple(tuple(g[i][j]*int(k == l) for j in range(n) for l in range(m))
                  for i in range(n) for k in range(m))
        rows = []
        for i in range(n):
            a = [1]+[i+2+j for j in range(m-1)]
            rows.append(tuple(int(k == 0)-F(2*a[0]*a[k], dot(a, a)) for k in range(m)))
        f = tuple(tuple(rows[i][k]*int(i == j) for j in range(n) for k in range(m))
                  for i in range(n))
        check("isometry", mul(f, transpose(f)) == eye(n))
        check("projection", mul(e, e) == e and trace(e) == 2*m)
        q = mul(mul(f, e), transpose(f))
        check("compression", trace(q) == 2)
        for i in range(n):
            for j in range(n):
                check("block", q[i][j] == g[i][j]*dot(rows[i], rows[j]))
        for h in range(n+1):
            p = tuple(tuple(int(i == j and i < h) for j in range(n)) for i in range(n))
            b = mul(mul(transpose(f), p), f)
            check("rank", trace(b) == h)
            loss = mul(sub(eye(n*m), e), mul(transpose(f), p))
            gain = mul(sub(eye(n), p), mul(f, e))
            check("upper", sum(dot(v, v) for v in loss) == h-trace(mul(p, q)))
            check("lower", sum(dot(v, v) for v in gain) == 2-trace(mul(p, q)))
            check("trace", sub(p, q) == sub(mul(p, sub(eye(n), q)), mul(sub(eye(n), p), q)))


def thresholds():
    for j in range(1, 128):
        vals = [F(i-j, 256) for i in range(0, 256, 11)]
        large = [v for v in vals if abs(v) > F(1, 8)]
        fourth = sum(v**4 for v in vals)
        check("number", len(large) <= 8**4*fourth)
        check("tail", sum(v*v for v in large) <= 64*fourth)
        check("young", 2*F(j, 32) <= 1+F(j, 32)**2)
    check("rho", F(5, 8) > F(3, 5) > F(1, 2))
    check("logs", F(33, 4)+5 == F(53, 4))
    check("coefficient", F(12, 2) * 2**4 / 2**4 == 6)


if __name__ == "__main__":
    separation()
    copies()
    thresholds()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
