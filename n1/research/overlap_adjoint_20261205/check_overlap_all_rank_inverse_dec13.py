"""Exact inverse-band, all-rank and rectangular residual tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


bands = [F(1, 2**j) for j in range(19)]
for i, j in product(range(17), range(13)):
    a = F(3, 2**i)
    b = F(j, 256)
    low = [t for t in bands if b <= a*t]
    high = [t for t in bands if b > a*t]
    check('partition', len(low)+len(high) == len(bands))
    check('geometric', sum((b/t)**2 for t in low) <= 4*a*a/3)
    check('complement', sum(t*t for t in high) <= 4*(b/a)**2/3)
    for q in (1, 3, 7):
        v = [F((q*k+j) % 11-5, 16) for k in range(len(low))]
        check('row split', sum(b*x/t for t, x in zip(low, v))**2 <=
              4*a*a/3*sum(x*x for x in v))

# A complete orthonormal sign basis, 15 modes at unit singular
# value and one at half. Frequencies have equal site modulus.
N = 16
grid = [[F((-1)**((x & y).bit_count()), 4) for y in range(N)] for x in range(N)]
for i, j in product(range(N), repeat=2):
    check('orthogonal', sum(x*y for x, y in zip(grid[i], grid[j])) == (i == j))

for copies in (1, 3, 11):
    for step in (1, 2, 5):
        y = [[F(((x+r+step)**2) % 17-8, 16) for r in range(copies)] for x in range(N)]
        m = [sum(z*z for z in row) for row in y]
        for a in (F(1, 3), F(1), F(2)):
            high = [F(0)]*N
            for t, freqs in ((F(1), range(1, N)), (F(1, 2), range(1))):
                for x in range(N):
                    if m[x] <= (a*t)**2:
                        continue
                    partial = sum((v*grid[x][i]/t)**2
                                  for i in freqs for v in y[x])
                    check('copies', partial == m[x]*len(freqs)/(N*t*t))
                    check('HS', partial <= m[x]*t*t)
                    high[x] += partial
            check('heavy', sum(high) <= 4*sum(v*v for v in m)/(3*a*a))
        # All coordinate subspaces in the cumulative ordering.
        for t, labels in ((F(1), range(1, N)), (F(1, 2), range(1))):
            for k in range(1, N+1):
                mass = sum(m[:k])*len(labels)/(N*t*t)
                check('rank cost', mass*mass <= k*sum(v*v for v in m))

for v, u, w in product(range(1, 17), range(1, 13), range(1, 9)):
    volume, rank, fourth = v**4, u**4, F(1, w**4)
    a2 = F(v*v, u*u*w*w)
    check('optimal', rank*a2 == volume*fourth/a2)
    s, t = F(u, v), F(1, w)
    if s <= 2*t:
        check('count', rank <= 16*volume*t**4)
    r = max(s, t)
    check('bottom', t*t*r*r/(s*s) <= t*t+t**4/s**2)

for p, q, h in ((3, 4, 5), (5, 12, 13), (8, 15, 17)):
    c, s = F(p, h), F(q, h)
    for a, b, d in product((F(-1), F(-1, 5), F(1, 8), F(1)), repeat=3):
        k = [c/b, s/d]
        l = [a*k[0]-c, a*k[1]-s]
        check('rectangular', l == [(a-b)*c/b, (a-d)*s/d])
        check('error', (c/a-k[0])**2+(s/a-k[1])**2 ==
              sum(x*x for x in l)/a**2)
        check('compress', (1/a-c*k[0]-s*k[1])**2 <= sum(x*x for x in l)/a**2)
        check('massless output', (-c)**2+(-s)**2 == 1)
print('Overlap all rank inverse:', sum(checks.values()), 'exact checks passed')
