"""Finite algebra for the axis recurrences on noncommuting color translations."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import comb

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


for n in range(1, 50):
    p = [F(comb(2*n, k), 4**n) for k in range(2*n+1)]
    check('mass', sum(p) == 1)
    check('variance', sum(x*(k-n)**2 for k, x in enumerate(p)) == F(n, 2))
    check('return', sum(x*x for x in p) == F(comb(4*n, 2*n), 16**n))
    check('maximum', max(p)**2*n <= 1)
    for k in range(4*n+1):
        check('double', sum(p[j]*p[k-j] for j in range(max(0, k-2*n), min(k, 2*n)+1))
              == F(comb(4*n, k), 16**n))

for d in range(1, 90):
    for k in range(d+1):
        x = F(k, d)
        check('contract', x*(1-x) <= (1-x*x)/2)
        check('energy', 2*(1-x) == 1-x*x+(1-x)**2)


def transpose(a):
    return list(zip(*a))


def mul(a, b):
    # Integer numerators. Rows of a are sparse for one-axis factors.
    out = []
    for row in a:
        new = [0]*len(b[0])
        for x, other in zip(row, b):
            if x:
                new = [v+x*y for v, y in zip(new, other)]
        out.append(new)
    return out


def lin(*terms):
    coeff, mats = zip(*terms)
    return [[sum(u*v for u, v in zip(coeff, col)) for col in zip(*rows)]
            for rows in zip(*mats)]


def inner(a, b):
    return sum(x*y for r, t in zip(a, b) for x, y in zip(r, t))


def norm2(a):
    return inner(a, a)


def identity(m):
    return [[int(x == y) for y in range(m)] for x in range(m)]


def shift(i, colors):
    m = colors*16
    out = [[0]*m for _ in range(m)]
    for x, j in product(range(16), range(colors)):
        # Cyclic permutations and diagonal rotations of determinant +1.
        k = (j+(i+1)*(1+x//2)) % colors
        sign = -1 if j < 2 and colors == 3 and (x+i*x+i) % 3 == 1 else 1
        out[x*colors+j][(x ^ (1 << i))*colors+k] = sign
    return out


def frames(colors):
    m = colors*16
    eye = identity(m)
    p = []
    for i in range(4):
        t = shift(i, colors)
        check('shift', mul(t, transpose(t)) == eye)
        p.append(lin((2, eye), (1, t), (1, transpose(t))))
    powers = [p]
    for _ in range(3):
        powers.append([mul(a, a) for a in powers[-1]])
    if colors == 3:
        check('noncommuting', any(mul(p[i], p[j]) != mul(p[j], p[i])
                                   for i in range(4) for j in range(i)))
    w = eye
    for j in range(3, -1, -1):
        den = 4**(2**j)
        p = powers[j]
        ds = [lin((den, eye), (-1, a)) for a in p]
        for a, d in zip(p, ds):
            dnext = lin((den**2, eye), (-1, mul(a, a)))
            check('recurrence', lin((2*den, d)) == lin((1, dnext), (1, mul(d, d))))
            check('second', 4*norm2(mul(d, mul(a, w))) <= norm2(mul(dnext, w)))
        for a, b in reversed(list(zip(p, ds))):
            new = mul(a, w)
            bw = mul(b, w)
            for d in ds:
                dw = mul(d, w)
                delta = inner(new, mul(d, new)) - den**2*inner(w, dw)
                check('first', delta == -2*den*inner(bw, dw)+inner(bw, mul(d, bw)))
                check('change', abs(delta) <= den*(2*norm2(bw)+norm2(dw)))
                comm = lin((1, mul(d, a)), (-1, mul(a, d)))
                check('move', mul(d, new) == lin((1, mul(a, dw)), (1, mul(comm, w))))
            w = new
    return w


scalar = frames(1)
color = frames(3)
for x in range(16):
    k2 = sum(t*t for t in scalar[x])
    check('scalar row', k2 == sum(t*t for t in scalar[0]))
    full_loss = 0
    for y in range(16):
        block = [row[y*3:y*3+3] for row in color[x*3:x*3+3]]
        k = scalar[x][y]
        check('convex row', all(sum(abs(t) for t in row) <= k for row in block))
        check('convex col', all(sum(abs(t) for t in row) <= k for row in transpose(block)))
        loss = 3*k*k-norm2(block)
        check('variance', loss >= 0)
        check('comparison', loss <= 2*k*(3*k-inner(block, identity(3))))
        full_loss += loss
    check('full loss', full_loss == 3*k2-norm2(color[3*x:3*x+3]))
print('Overlap axis averages:', sum(checks.values()), 'exact checks passed')
