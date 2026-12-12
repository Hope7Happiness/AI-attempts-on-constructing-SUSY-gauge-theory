"""Exact series, harmonic-band and compression tests. No numerical Bessel calls."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, comb, prod

counts = Counter()


def check(test, name):
    assert test, name
    counts[name] += 1


def coefficients(order):
    # Formal exponential of the shifted cosine corrections, before integration.
    # Entry j maps the even degree in w to the coefficient at beta^(-j).
    a = [{0: F(1)}]
    for j in range(1, order+1):
        row = Counter()
        for k in range(1, j+1):
            fac = F(k*(-1)**(k+1), j*factorial(2*k+2))
            for i, v in a[j-k].items():
                row[i+2*k+2] += fac*v
        a.append(row)
    polys = []
    for j, w in enumerate(a):
        check(max(w) <= 4*j, "shifted degree")
        p = Counter()
        for i, x in w.items():
            for k in range(0, i+1, 2):
                moment = prod(range(1, i-k, 2))
                p[k//2] += x*comb(i, k)*(-1)**(k//2)*moment
        polys.append(p)
    check(polys[1] == {0: F(1, 8), 1: F(-1, 4), 2: F(1, 24)}, "P1")
    return polys


def times(a, b):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(len(a))]


def invert(a):
    assert a[0] == 1
    out = [F(1)]
    for k in range(1, len(a)):
        out.append(-sum(out[j]*a[k-j] for j in range(k)))
    return out


def fixed_label(p, y):
    # Re-expand (6) at fixed integer y, normalized by sqrt(2 pi beta).
    n = len(p)
    gauss = [F((-y*y)**j, 2**j*factorial(j)) for j in range(n)]
    correction = [F(0)]*n
    for j, poly in enumerate(p):
        for k, x in poly.items():
            if j+k < n:
                correction[j+k] += x*y**(2*k)
    return times(gauss, correction)


def verify_bessel():
    polys = coefficients(10)
    a = [fixed_label(polys, y) for y in range(19)]
    for y, seq in enumerate(a):
        for j, t in enumerate(seq):
            # independent fixed-index coefficients, successive odd squares
            p = prod(4*y*y-(2*k+1)**2 for k in range(j))
            check(t == F((-1)**j*p, 8**j*factorial(j)), "Bessel coefficient")
        if 0 < y < len(a)-1:
            for j in range(1, len(seq)):
                check(a[y-1][j]-a[y+1][j] == 2*y*seq[j-1], "Bessel recurrence")
    unit = [F(1)]+[F(0)]*(len(polys)-1)
    for y, yp, z, zp in product(range(1, 5), repeat=4):
        # Active bonds with shifted labels y -> yp, z -> zp.
        source = times(a[y], a[z])
        target = times(a[yp], a[zp])
        ratio = times(times(a[y], invert(a[yp])), times(a[z], invert(a[zp])))
        check(times(target, ratio) == source, "multibond direction")
        check(times(times(a[y], invert(a[y])), ratio) == ratio, "idle link")
        check(times(invert(ratio), ratio) == unit, "reciprocal")
        check(ratio[1] == F(yp**2+zp**2-y*y-z*z, 2), "leading shift")


def verify_band():
    for l in range(20):
        support = {l}
        for b in range(12):
            check(len(support) <= 2*b+1 <= 3**b, "harmonic row count")
            check(all(abs(lp-l) <= b for lp in support), "total shift")
            check(all(1+lp*(lp+2) == (lp+1)**2 for lp in support), "Casimir")
            support = {j for lp in support for j in (lp-1, lp+1) if j >= 0}


def verify_compression():
    # Rank-one Q in a two-state thermal law. Check raised norms exactly.
    for power, k in product((1, 2, 3, 5), range(1, 14)):
        x, y, w = F(1, 4), F(3, 4), F(k, 14)
        check((w*x+(1-w)*y)**power <= w*x**power+(1-w)*y**power, "compression")
    # e_{out,in} = (L_in/L_out) - (L_out/L_in)*P_{out,in}.
    for left, right, p in product(map(F, [1, 2, 7]), [F(1, 5), F(3)], [F(-3), F(2)]):
        err = right/left-left*p/right
        check(err == left/right*((right/left)**2-p), "symmetric placement")
        check(right**2 == left**2*p+left*err*right, "transfer placement")


if __name__ == "__main__":
    verify_bessel()
    verify_band()
    verify_compression()
    print(dict(counts))
    print("Exact finite checks passed:", sum(counts.values()))
