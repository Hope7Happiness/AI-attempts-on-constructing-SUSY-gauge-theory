"""Conditioning and erasing exact high labels including forced marks."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


def subsets(u, j):
    return [frozenset(v) for v in combinations(sorted(u), j)]


def weight(v, s):
    return prod(1-x if i in s else x for i, x in enumerate(v))


def symmetric(w, u, j):
    return sum((prod(w[i] for i in s) for s in subsets(u, j)), F(0))


values = [F(0), F(1, 25), F(1, 5), F(1, 2), F(3, 4), F(1)]
for n in range(4):
    v = [*values[n:], *values[:n], F(n, 4)]
    u = frozenset(range(len(v)))
    for h2 in (F(1, 100), F(1, 25), F(1, 8), F(1, 5)):
        low = frozenset(i for i in u if v[i] <= h2)
        high = u-low
        w = [F(0) if i in low else (1-x)/x for i, x in enumerate(v)]
        check('split', sum(z*z for z in w) <=
              sum(w[i]**2 for i in u if v[i] > F(1, 5))+len(v)/h2**2)
        for i in u:
            check('slots', v[i]*w[i] == (1-v[i])*(i in high))
        for j in range(len(v)):
            for k in range(1, len(v)-j+1):
                mapped = defaultdict(F)
                count = comb(j+k, k)
                for r in subsets(u, j+k):
                    mass = weight(v, r)
                    for erased in subsets(r & high, k):
                        mapped[r-erased] += mass/count
                grouped = defaultdict(lambda: [F(0), F(0)])
                for s in subsets(u, j):
                    y = symmetric(w, u-s, k)
                    mass = weight(v, s)
                    check('erasure', mapped[s]*count == mass*y)
                    grouped[s & low][0] += mass
                    grouped[s & low][1] += mass*y
                for f, (m, my) in grouped.items():
                    if m:
                        r = j-len(f)
                        check('conditional', my*symmetric(w, high, r) ==
                              m*comb(r+k, k)*symmetric(w, high, r+k))
                        check('support', all(v[i] for i in low-f))
        for j in range(len(high)):
            e = symmetric(w, high, j)
            total = sum(prod(w[i] for i in s)*sum(w[i] for i in high-s)
                        for s in subsets(high, j))
            check('ratio', total == (j+1)*symmetric(w, high, j+1))
            if e:
                inc = [sum(prod(w[i] for i in s) for s in subsets(high, j)
                           if a in s)/e for a in high]
                for (a, p), (b, q) in combinations(zip(high, inc), 2):
                    joint = sum(prod(w[i] for i in s) for s in subsets(high, j)
                                if a in s and b in s)/e
                    check('negative covariance', joint <= p*q)

# Write beta=B, log beta=L. Treat them as separate positive values
# in these algebraic identities. Squaring the cross term avoids roots.
for i, l in product(range(12, 26), range(2, 11)):
    b = 2**i
    sigma, q2 = F(1, b*l*l), F(l*l, b)
    u2 = F(l, b)
    check('balance', 1/(b*b*sigma) == q2)
    check('threshold', u2**2*b == q2 and (u2*b)**2 == l*l)
    check('variance', q2*q2/l**2 == q2/b)
    check('rare', l*l*b*sigma == 1)
    for a in (F(1, b), F(1, l**2), F(1, 2*l**2)):
        check('layer', a*a*(a*l)**3/l**2 <= a**4)
    for k, c in product((1, 19, b, b*b), (1, 3, 9)):
        v = b*b
        bound = v*sigma/4+c*c*k/(b*b*sigma)
        check('exceptional', bound*bound >= F(c*c*k*v, b*b))
print('Overlap threshold erasure:', sum(checks.values()), 'exact checks passed')
