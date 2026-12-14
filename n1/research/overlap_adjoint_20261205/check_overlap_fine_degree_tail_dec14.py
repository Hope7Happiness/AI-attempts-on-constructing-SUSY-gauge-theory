"""Finite identities and inequalities for fine and terminal degree separation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

hits = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError((label, hits[label]))
    hits[label] += 1


def convolution(p, q):
    result = [F(0)] * (len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i+j] += a*b
    return result


# Independent evaluation of the coefficient sum with arbitrary positive
# mixtures, including fields without a nonzero massless constant term.
for R, n, mode in product((2, 4, 6, 12), (2, 5, 11), range(5)):
    u = F(1, n)
    h = {(a, b): F(1+(3*a+5*b+mode) % 11, 1+a+b)
         for a in range(R+1) for b in range(R+3)
         if (a+b) % 2 == 0 and (mode != 1 or a+b)
         and (mode != 2 or a == R) and (mode != 3 or not a)
         and (mode != 4 or b < 2)}
    weighted = Counter()
    for (a, b), coeff in h.items():
        weighted[a] += coeff*u**(a+b)
    H = sum(weighted.values())
    marked = H-weighted[0]
    series = [F(0)]*(R+1)
    for (a, b), coeff in h.items():
        p = [coeff*u**b]
        for _ in range(a):
            p = convolution(p, [u, 1])
        for i, v in enumerate(p):
            series[i] += v
    for i, coeff in enumerate(convolution(series, series)):
        direct = sum(wa*wb*comb(a+b, i)
                     for a, wa in weighted.items()
                     for b, wb in weighted.items())
        check('rectangular coefficient', coeff*u**i == direct)
        bound = 2*H*marked if i <= R else marked**2
        check('one or two marked', 0 <= direct <= 4**R*bound
              if i else direct == H**2)
        for a, b in product(weighted.keys(), repeat=2):
            if comb(a+b, i):
                check('support', (a > 0)+(b > 0) >= (i > 0)+(i > R))

# All nonzero entries of a terminal pair map, spanning zero and positive
# weights. The auxiliary contact raises fine degree by two per pair.
terms = {(0, 0), (0, 2), (1, 1), (2, 2)}
for R in (2, 4, 6, 8, 12):
    support = {(0, 0)}
    for _ in range(R):
        support = {(i+a, j+b) for i, j in support for a, b in terms}
    for i, j in sorted(support):
        check('terminal map', 0 <= i <= j <= 2*R and not (j-i) % 2)
        for mixed in range(i+1):
            h = i-mixed
            for fine, aux in product(range(h % 2, 13, 2), range(3)):
                f = fine+mixed+2*aux
                check('contact parity', (f-j) % 2 == 0)
                cap = (f+j)//2
                threshold = max(f-1, 0)
                check('input filtration',
                      h <= min(2*R, 2*cap-threshold))
    for denom, ratio in product((1, 2, 9), (1, 3, 7, 22)):
        eta = F(1, denom)
        u = eta/ratio
        # Squared costs with a common constant suppressed.
        costs = [(1 if h == 0 else eta if h <= R else eta**2)/u**h
                 for h in range(2*R+1)]
        check('monotone', costs == sorted(costs))
        check('odd terminal', costs[-2] == u*costs[-1])
        for h, m in product(range(2*R+1), range(2*R+1)):
            if h+m <= 2*R:
                check('mixed parity', costs[h]*u**m <= costs[-1]*u**((h+m) % 2))

# Bound nonnegative squared-norm profiles by their two parity masses.
for R, n, denominator in product((2, 6, 12), (2, 5), (1, 2, 3, 7)):
    u, r = F(1, n), F(1, denominator)
    profile = [F((7*f+2*R) % 13, 1+f) for f in range(6*R+1)]
    for j in range(1, len(profile)+3):
        for e in (0, 1):
            actual = sum(profile[f]*r**f for f in range(j+e, len(profile), 2))
            bound = r**(j+e)*sum(profile[(j+e) % 2::2])
            check('orthogonal tail', actual <= bound)
        # In (2) raise the squared comparison to the jth power.
        power = 2*R-int(j % 2 and j <= 2*R-1)
        for e in (0, 1):
            exponent = -2*R*j+power*(j+e)+((j+e) % 2)*j
            check('full weight', exponent >= 0)
        for a in range(1, 2*R+2):
            if j <= 2*a:
                d = min(2*R, 2*a-j)
                for h in range(d+1):
                    check('capped weight', u**(d-h) <= 1)
                if j == 1 and a <= R:
                    check('fixed degree', 1+d == 2*a)
print(dict(hits))
print('Overlap fine degree tail:', sum(hits.values()), 'exact checks passed')
