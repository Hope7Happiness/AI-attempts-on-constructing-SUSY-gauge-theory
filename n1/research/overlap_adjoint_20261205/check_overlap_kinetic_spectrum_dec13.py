"""Exact thermal grid, split frequencies and localization checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


# a+b sqrt(2) signs. The full free overlap at N=4 uses only this
# field after comparison to a squared singular threshold.
def sgn(a, b=0):
    if a == 0 or b == 0 or a*b > 0:
        return 1 if a+b > 0 else -1 if a+b < 0 else 0
    return sgn(a)*sgn(a*a-2*b*b)


def below(p, t2):
    cos = [1, 0, -1, 0]
    a = 3-sum(cos[i] for i in p[:3])
    b = F(1 if p[3] in (1, 2) else -1, 2)
    g = F(1, 2) + sum(i % 2 for i in p[:3])
    y = 2*t2-1
    if sgn(a, b) != sgn(y):
        return sgn(a, b) < sgn(y)
    return sgn(y)*sgn((1-y*y)*(a*a+2*b*b)-y*y*g, (1-y*y)*2*a*b) <= 0


def phases(setp, z):
    out = [0]*4
    for p in setp:
        j = (2*sum(x*y for x, y in zip(p, z))+z[3]) % 8
        out[j % 4] += 1 if j < 4 else -1
    return out


def turn(q, k):
    out = [0]*4
    for i, x in enumerate(q):
        j = (i+k) % 8
        out[j % 4] = x if j < 4 else -x
    return out


def diff(q, r):
    return [a-b for a, b in zip(q, r)]


grid = set(product(range(4), repeat=4))
old = set()
for t2 in (F(0), F(1, 6), F(1, 2), F(4, 5), F(9, 10), F(49, 50), F(1)):
    band = {p for p in grid if below(p, t2)}
    check('nested', old <= band and (t2 != 0 or not band))
    old = band
    for axis in range(4):
        moved = {tuple((x+(axis == i)) % 4 for i, x in enumerate(p)) for p in band}
        for z in product(range(-2, 2), repeat=4):
            q = phases(band, z)
            r = turn(q, 2*z[axis])
            check('boundary', diff(r, q) == diff(phases(moved-band, z),
                                                  phases(band-moved, z)))
            if axis == 3:
                check('seam', phases(band, (*z[:3], z[3]+4)) == [-v for v in q])
check('full', old == grid)

# A rectangular stack in two dimensions, normalized with rational rotations.
for p, q, h in ((3, 4, 5), (5, 12, 13), (7, 24, 25), (8, 15, 17)):
    c, s = F(p, h), F(q, h)
    for a, b, x, y in product((F(0), F(1, 5), F(1, 2), F(1)), repeat=4):
        check('subspace', (c*x+s*y)**2 <= x*x+y*y)
        bb = c*c*a+s*s*b
        dd = s*s*a+c*c*b
        off = c*s*(a-b)
        check('off diagonal', off*off <= bb*dd)
        check('two traces', 1-bb == 1-a-b+dd)
        check('split', (c*a*x+s*b*y)**2 <= 2*c*c*a*a*x*x+2*s*s*b*b*y*y)
        check('frequency', (a-x)**2*c*c+(b-x)**2*s*s ==
              x*x-2*x*bb+c*c*a*a+s*s*b*b)
        for d in (F(1, 5), F(1, 3)):
            leakage = c*c*int(abs(a-x) >= d)+s*s*int(abs(b-x) >= d)
            check('separation', d*d*leakage <= (a-x)**2*c*c+(b-x)**2*s*s)

for i in range(1, 50):
    r = F(1, 2**i)
    alpha = r**12
    delta, m, b = r**4, r**(-3), r**(-2)
    check('shell', sum(2**j for j in range(4*i+1)) <= 2/delta)
    check('projection', alpha/delta == delta**2)
    check('middle', alpha*m*m <= delta)
    check('loss', b**(-2) == b**4*alpha == delta)
    check('high', m**(-2) <= delta and alpha**4 <= delta)
    check('ordered displacement', r**6+alpha <= 2*delta)
    check('range', m >= 1+delta)
print('Overlap kinetic spectrum:', sum(checks.values()), 'exact checks passed')
