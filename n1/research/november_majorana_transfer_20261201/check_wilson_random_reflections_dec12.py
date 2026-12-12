"""Exact finite checks of the fold, cut, source and grid identities."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

checks = Counter()
rng = Random(270535)


def ck(key, v):
    if not v:
        raise AssertionError(key)
    checks[key] += 1


# Sites even, crossing link midpoints odd, doubled circle.
def fold(x, c, n, side):
    y = (x-c) % (2*n)
    return (c+side*min(y, 2*n-y)) % (2*n)


for n in range(8, 37):
    cuts = range(1, 2*n, 2)
    circle = range(2*n)
    for c in cuts:
        ck("planes", (c+n) % 2 == (n+1) % 2)
        a = Counter(fold(x, c, n, 1) for x in circle)
        b = Counter(fold(x, c, n, -1) for x in circle)
        for x in circle:
            ck("fair descendant", a[x]+b[x] == 2)
            ck("grid type", fold(x, c, n, 1) % 2 == x % 2)
    for length in range(1, n+1):
        for offset in range(2):
            total = 0
            for c in cuts:
                points = {fold(x+offset, c, n, 1) for x in range(length+1)}
                d = len(points)-1
                total += d
                ck("nonexpanding", d <= length)
                if any(length <= 4*((p-offset) % (2*n)) <= 3*length
                       for p in (c, c+n)):
                    ck("central cut", 4*d <= 3*length)
            ck("mean shortening", F(total, n) <= length-F(max(0, length-16)**2, 32*n))
    for r in range(1, min(4, n//4)):
        touches = sum(min(c % n, n-(c % n)) <= 2*r for c in cuts)
        ck('cube hit', touches <= 4*r+2)

# Reversing the order of independent folds gives exactly the same
# distribution of images. Test the support of a terminal descendant.
for n in (5, 6, 7, 8, 9):
    cuts = list(product(range(1, 2*n, 2), (1, -1)))
    hist = Counter()
    for seq in product(cuts, repeat=2):
        positions = set(range(2*n))
        old = {1, 2}
        for c, side in seq:
            old = {x for x in range(2*n) if fold(x, c, n, side) in old}
        for c, side in reversed(seq):
            positions = {fold(x, c, n, side) for x in positions}
        ck('inverse image', bool(old) == bool(positions.intersection({1, 2})))
        hist.update(positions)
    ck('translation invariance', len({hist[i] for i in range(0, 2*n, 2)}) == 1)
    ck('midpoint invariance', len({hist[i] for i in range(1, 2*n, 2)}) == 1)

# Quaternion units. Finite Haar group verifies the two half-link
# integrations including joint signed functions and reversed orientation.
def mul(x, y):
    a, b, c, d = x
    w, z, v, u = y
    return (a*w-b*z-c*v-d*u, a*z+b*w+c*u-d*v,
            a*v-b*u+c*w+d*z, a*u+b*v-c*z+d*w)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


Q = [tuple(s*(i == j) for i in range(4)) for s in (-1, 1) for j in range(4)]
for g, h, k in product(Q, repeat=3):
    ck('unit', mul(inv(g), g) == (1, 0, 0, 0))
    ck('orientation', mul(mul(g, inv(h)), h) == g)
    ck('compose', mul(mul(g, h), k) == mul(g, mul(h, k)))
for dim in range(1, 8):
    f = {g: rng.randrange(-5, 6)**dim for g in Q}
    for x in Q:
        left = sum(f[g]*f[h] for g, h in product(Q, repeat=2) if mul(g, inv(h)) == x)
        right = sum(f[mul(x, h)]*f[h] for h in Q)
        ck("Haar gluing", left == right)

# Genuine two-mode Fock operators, noncommuting positive density.
def transpose(a):
    return tuple(zip(*a))


def mm(a, b):
    return tuple(tuple(sum(u*v for u, v in zip(x, y)) for y in transpose(b)) for x in a)


I = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))
c = [tuple(tuple((-1)**((j & (2**k-1)).bit_count())*int(
    j & (2**k) != 0 and i == j-2**k) for j in range(4)) for i in range(4)) for k in range(2)]
lists = [I, *c, mm(*c), mm(*reversed(c))]
for t in range(1, 18):
    s = ((t+1, 0, 0, -1), (0, t+2, 1, 0), (0, 1, t+1, 0), (-1, 0, 0, t+3))
    B = mm(s, s)
    for a, b in product(lists, repeat=2):
        L = mm(a, s)
        R = mm(s, transpose(b))
        ck('coincident', mm(L, R) == mm(a, mm(B, transpose(b))))
        ck('mirror I', mm(L, transpose(L)) == mm(a, mm(B, transpose(a))))
        ck('mirror J', mm(transpose(R), R) == mm(b, mm(B, transpose(b))))
ck('contact', mm(c[0], transpose(c[0])) != mm(transpose(c[0]), c[0]))

for mass in (F(-1, 2592), F(1, 2592)):
    for w in product((F(0), F(1, 5), F(3, 5), F(1), F(2)), repeat=4):
        lhs = (mass+sum(w))**2+sum(u*(2-u) for u in w)
        rhs = mass**2+2*(1+mass)*sum(w)+2*sum(u*v for j, u in enumerate(w) for v in w[j+1:])
        ck('free floor', lhs == rhs >= mass**2)
print(dict(checks))
print('Total', sum(checks.values()))
