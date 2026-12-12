"""Finite open-box, reflected join and determinant checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

checks = Counter()
rng = Random(620519)


def ok(kind, test):
    if not test:
        raise AssertionError(kind)
    checks[kind] += 1


def endpoint(x, run):
    i, k, mode = run
    return tuple(v+k*(j == i) for j, v in enumerate(x))


def walk(origin, runs, q):
    x = origin
    for r in runs:
        x = endpoint(x, r)
        assert all(0 <= j < q for j in x)
    return x


def tree(x):
    return [(i, k, "smooth" if i else "raw") for i, k in enumerate(x)]


def segments():
    for q in (7, 11, 18):
        for _ in range(300):
            x = tuple(rng.randrange(q) for _ in range(4))
            i = rng.randrange(4)
            v = rng.randrange(q)-x[i]
            t = (i, v, "raw")
            y = endpoint(x, t)
            word = tree(x)+[t]
            origin = (0,)*4
            for j in range(4, i+1, -1):
                a, b = word[j-1:j+1]
                ok("original transverse", a[0] > i and a[2] == "smooth"
                   and b == t)
                z = walk(origin, word[:j-1], q)
                ok("ordered exchange", walk(z, [b, a], q) == walk(z, [a, b], q))
                word[j-1:j+1] = [b, a]
                ok("unchanged endpoint", walk(origin, word, q) == y)
            ok("replacement cost", word[i+1] == t and word[i] == tree(x)[i])
            word[i:i+2] = [(i, word[i][1]+v, word[i][2])]
            ok("backtracking", word == tree(y))
            for d in (1, 2, 5):
                cube = [(min(s, q-d), min(s, q-d)+d) for s in x]
                ok("internal averaging", all(0 <= a <= j < b <= q
                                              for (a, b), j in zip(cube, x)))


def bumps():
    for r in range(2, 11):
        q = 3*r+1
        weights = []
        for x in range(q):
            w = [max(0, r-abs(a-x)) for a in range(q)]
            ok("lower edge", 2*sum(w) >= r*r)
            weights.append([F(a, sum(w)) for a in w])
        for a, b in zip(weights, weights[1:]):
            c = sum(min(v, w) for v, w in zip(a, b))
            ok("mass", sum(a) == sum(b) == 1)
            ok("common part", sum(abs(v-w) for v, w in zip(a, b)) == 2*(1-c))
            ok("variation", 2*(1-c)*r <= 4)


def gluing():
    for q, n in product((3, 5, 9), (2, 4, 6)):
        def fold(s):
            part, pos = divmod(s % (q*n), q)
            return q-1-pos if part % 2 else pos
        for seam, y in product(range(q-1, q*n, q), range(q*n)):
            ok("seam vertices", fold(seam) == fold(seam+1))
            if y % q == q-1:
                ok("double seam", fold(y) == fold(y+1))
            else:
                u = ((fold(seam), fold(y)), (fold(seam), fold(y+1)))
                v = ((fold(seam+1), fold(y+1)), (fold(seam+1), fold(y)))
                ok("tangent inverse", u == v[::-1] and u[0] != u[1])
        for extra in range(q):
            length = q*n+extra
            full = n-int(extra != 0)
            ok("box share", 3*full*q >= length)


def vacuum():
    for x, u, s in product((F(k, 25) for k in range(26)),
                           (F(1, 8), F(1, 3), F(2, 3)), (F(1, 10), F(1, 20))):
        # Squared moduli. One full quartet gives one such factor.
        ok("shift charge", max(x, u*u)/(x+s*s) <= (u*u/(s*s) if x <= u*u else 1))
        last = None
        for j in range(11):
            m = F(j, 10)
            y = m*m+(1-m*m)*x
            if y == 0:
                ok("singular sector", x == j == 0)
                continue
            now = max(y, u*u)/y
            ok("monotone release", now >= 1 and (last is None or now <= last))
            ok("skew pairs", max(y, u*u)**4 == (y*now)**4)
            last = now
    for j in range(4, 30):
        # Subtracted scalar traces through degree three at both shifts.
        x, y = F(3*j-2, j), F(3*j-1, j)
        for k in range(1, 4):
            ok("trace perturbation", abs(x**k-y**k) <= k*3**(k-1)*abs(x-y))


def exponents():
    l, d, r, a = F(103, 100), F(1, 5), F(27, 100), F(51, 50)
    ok("open cost", l > a > 1)
    ok("segment", r+(d-1)/2 < 0)
    ok("smoothing", (r-1)/2 < -r)
    ok("Jacobian", 6-l-d > 4 > a)
    ok("analytic cost", 4*r == F(27, 25) and 4*r > a)
    ok("shift cost", 2-r > 4*r)
    for n in range(1, 35):
        for i in range(1, 3):
            q, extent = 3**n, 32*3**(n+i)
            ok("even tiling", extent % (2*q) == 0)


if __name__ == "__main__":
    segments()
    bumps()
    gluing()
    vacuum()
    exponents()
    print(dict(checks))
    print("Total", sum(checks.values()))
