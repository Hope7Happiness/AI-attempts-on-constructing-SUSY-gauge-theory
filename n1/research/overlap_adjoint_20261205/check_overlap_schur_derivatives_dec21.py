"""Exact tests for symmetric response tensors and fixed-space Schur reduction."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from math import comb, factorial, prod
from random import Random

rng = Random(3052121)
counts = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    counts[label] += 1


def symmetric_tensor(d, n):
    table = {}
    for index in combinations_with_replacement(range(n), d):
        table[index] = F(rng.randrange(-3, 4), rng.randrange(1, 10))
    return {i: table[tuple(sorted(i))] for i in product(range(n), repeat=d)}


def norm2(x):
    return sum(v*v for v in x.values())


def evaluate(x, vector):
    return sum(v*prod(vector[i] for i in idx) for idx, v in x.items())


def mult(x, y, n):
    a, b = len(next(iter(x))), len(next(iter(y)))
    slots = range(a+b)
    choices = list(combinations(slots, a))
    res = {}
    for idx in product(range(n), repeat=a+b):
        res[idx] = sum(x[tuple(idx[j] for j in keep)] *
                       y[tuple(idx[j] for j in slots if j not in keep)]
                       for keep in choices)/len(choices)
    return res


def contract(x, u, n):
    d, k = len(next(iter(x))), len(next(iter(u)))
    return {idx: comb(d, k)*sum(v*x[j+idx] for j, v in u.items())
            for idx in product(range(n), repeat=d-k)}


def splits(x, y, u, n):
    a, b, k = map(lambda t: len(next(iter(t))), (x, y, u))
    result = Counter()
    for h in range(max(0, k-b), min(a, k)+1):
        t = k-h
        piece = Counter()
        for idx, v in u.items():
            first = {i: x[idx[:h]+i] for i in product(range(n), repeat=a-h)}
            second = {i: y[idx[h:]+i] for i in product(range(n), repeat=b-t)}
            for j, value in mult(first, second, n).items():
                piece[j] += value*v
        check("split HS", norm2(piece) <= norm2(x)*norm2(y)*norm2(u))
        for j, value in piece.items():
            result[j] += value*comb(a, h)*comb(b, t)
    return dict(result)


def polynomial_tests():
    for n, bound in ((2, 4), (3, 3), (4, 2)):
        for a, b in product(range(bound+1), repeat=2):
            x, y = symmetric_tensor(a, n), symmetric_tensor(b, n)
            xy = mult(x, y, n)
            check("orthogonal symmetrization", norm2(xy) <= norm2(x)*norm2(y))
            for _ in range(3):
                t = [F(rng.randint(-7, 7), 9) for j in range(n)]
                check("diagonal product", evaluate(xy, t) == evaluate(x, t)*evaluate(y, t))
            for k in range(1, a+b+1):
                u = symmetric_tensor(k, n)
                check("all Leibniz splits", contract(xy, u, n) == splits(x, y, u, n))
    for m in range(1, 17):
        # U=identity/m has HS norm one on m^2 dimensions and split
        # operator norm 1/m. For F,L linear, D_U(FL)=<F,L>/m.
        entries = [F(rng.randint(-3, 4), 5) for j in range(m*m)]
        more = [F(rng.randint(-3, 4), 7) for j in range(m*m)]
        check("unit flattening", sum(F(1, m)**2 for i in range(m*m)) == 1)
        mixed = sum(a*b/m for a, b in zip(entries, more))
        check("mixed contraction", mixed**2*m*m <= sum(a*a for a in entries)*sum(b*b for b in more))
        for r in range(1, 2*m+1):
            for s in range(1, r+1):
                # Surviving middle binomial after dropping all terms >s.
                check("middle term", sum(comb(2*s, j) for j in range(2*s+1)
                                          if j <= s and 2*s-j <= s) == comb(2*s, s))
    # Indefinite quadratic matrices can have negative mixed inner
    # products. The proof uses the full sum and all contraction splits.
    x = {(0, 0): F(1), (0, 1): F(0), (1, 0): F(0), (1, 1): F(-1)}
    y = {(0, 0): F(0), (0, 1): F(1), (1, 0): F(1), (1, 1): F(0)}
    xx, yy = mult(x, x, 2), mult(y, y, 2)
    check("negative cross term", sum(v*yy[i] for i, v in xx.items()) < 0)
    check("real sum", norm2({i: xx[i]+yy[i] for i in xx}) == F(8, 3))


# Two spin components, doubled for a real quaternionic pair in the
# singular spectrum. Tensoring by an identity does not change (7).
unit = (F(1), F(0), F(0), F(1))
gamma = (F(1), F(0), F(0), F(-1))


def mul(a, b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))
                 for i in range(2) for j in range(2))


def plus(a, b):
    return tuple(u+v for u, v in zip(a, b))


def times(s, a):
    return tuple(s*v for v in a)


def invert(a):
    x, y, z, t = a
    return times(1/(x*t-y*z), (t, -y, -z, x))


def circle(t):
    return 2*t/(1+t*t), (1-t*t)/(1+t*t)


def overlap(t):
    s, c = circle(t)
    return s*s, s*c, -s*c, s*s


def schur_tests():
    for t in range(-5, 6):
        low = overlap(F(t, 70))
        for y in range(1, 6):
            high = overlap(F(y, 7))
            for k in range(-4, 5):
                s, c = circle(F(k, 21))
                n = 2*32*3**(k+4)
                aa = plus(times(c*c, low), times(s*s, high))
                ab = times(s*c, plus(low, times(-1, high)))
                bb = plus(times(s*s, low), times(c*c, high))
                correction = times(-1, mul(invert(bb), ab))
                schur = plus(aa, mul(ab, correction))
                check("hard graph", plus(ab, mul(bb, correction)) == times(0, unit))
                check("graph intertwining",
                      times(n, mul(gamma, schur)) ==
                      times(n/c, mul(mul(gamma, low),
                                     plus(times(c, unit), times(s, correction)))))
                check("chiral hermiticity",
                      mul(mul(gamma, schur), gamma) ==
                      (schur[0], schur[2], schur[1], schur[3]))
                check("chiral compression",
                      mul(schur, mul(gamma, schur)) == times(schur[0], gamma))
                if t == 0:
                    check("exact accidental zeros", schur == times(0, unit))
    for q in range(1, 6):
        for h in (0, 2, 4):
            for _ in range(70):
                heights = [F(rng.randrange(8), 9) for j in range(q)]
                slots = [F(0)]*(2*h)+[v*v for v in heights for _ in range(4)]
                e = [F(1)]+[F(0)]*(4*q)
                for slot in slots:
                    for j in range(4*q, 0, -1):
                        e[j] += slot*e[j-1]
                check("exterior fourth power", e[4*q] == prod(heights)**8)
                if q == 1:
                    check("quartet norm", sum(slots) == 4*heights[0]**2)


def thresholds():
    for i in range(1, 31):
        xi = F(i, 31)
        for j in range(1, i+1):
            threshold = F(j, 32)
            for order in range(1, 9):
                eta = (xi-threshold)/(2*order)
                a = 9
                k = 1+int((4*a+2)/eta)
                check("truncation", k >= order and -(k+1)*eta < -4*a)
                check("Schur jet power", 2-10+2*xi-2*order*eta > -8+2*threshold > -a)
                check("unscaled slot", 2+(-10+2*threshold) == -8+2*threshold)
                check("one placement", -4 > -5+xi)
                check("inverse cost", 10-2*threshold == 8+2*(1-threshold))


if __name__ == "__main__":
    polynomial_tests()
    schur_tests()
    thresholds()
    for item, value in sorted(counts.items()):
        print(item, value)
    print("PASS", sum(counts.values()), "exact assertions")
