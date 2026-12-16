"""Rational checks of Wilson slice covariance, issue 270."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

counts = Counter()


def test(label, statement):
    if not statement:
        raise AssertionError((label, counts[label]))
    counts[label] += 1


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col))
                       for col in transpose(b)) for row in a)


def scale(k, a):
    return tuple(tuple(k*x for x in row) for row in a)


def add(a, b):
    return tuple(tuple(x+y for x, y in zip(row, other))
                 for row, other in zip(a, b))


def outer(v):
    return tuple(tuple(x*y for x in v) for y in v)


ident = tuple(tuple(Q(i == j) for i in range(3)) for j in range(3))
zero = scale(0, ident)
# Real mode cross products with rational transverse frame, frequency and gap.
for i, j, k in product(range(1, 8), range(-2, 3), range(-2, 3)):
    b = Q(i, 10)
    s, d = 4*b/(1-b*b), 2*(1+b*b)/(1-b*b)
    if s*s > 12:
        continue
    v = (Q(j), Q(k), Q(1))
    v2 = sum(x*x for x in v)
    u = tuple(row[2] for row in add(ident, scale(-2/v2, outer(v))))
    x, y, z = u
    curl = scale(s, ((0, -z, y), (z, 0, -x), (-y, x, 0)))
    P = add(ident, scale(-1, outer(u)))
    X = mul(transpose(curl), curl)
    H = scale(s*d, P)
    D = scale(d/s, transpose(curl))
    inv = scale(1/(s*d), curl)
    G = mul(inv, transpose(curl))
    test("dispersion", d*d == 4+s*s and X == scale(s*s, P))
    test("gap", mul(H, H) == mul(X, add(X, scale(4, ident))))
    test("bounded factor", mul(D, curl) == H)
    test("zero block", mul(outer(u), D) == mul(D, outer(u)) == zero)
    test("squared factor", mul(transpose(D), D)
         == add(scale(4, P), mul(curl, transpose(curl))))
    test("inverse", mul(D, inv) == mul(inv, D) == P)
    test("mixed sign", scale(Q(-1, 4), mul(D, G))
         == scale(Q(-1, 4), transpose(curl)))
    test("angular block", mul(mul(D, G), transpose(D)) == H)
    test("ordered reversal", scale(Q(1, 4), mul(D, G))
         == scale(Q(1, 4), transpose(curl)))
    for h, m in product(range(6), repeat=2):
        # Gram of real coordinates in a transverse and a null direction.
        f = (Q(2, 3), Q(h, 5), Q(-1, 7))
        p = (Q(m, 6), Q(-h, 4), Q(1, 3))
        r = mul(D, transpose((f,)))
        cross = sum(a*t[0] for a, t in zip(p, r))
        a2 = sum((a+t[0]/4)**2 for a, t in zip(p, r))
        n2 = sum(a*t for a, t in zip(f, u))**2
        c2 = sum(t*t for t in mul((f,), curl)[0])
        test("energy and null correction", a2+n2/4 ==
             sum(t*t for t in p)+(4*sum(t*t for t in f)+c2)/16+cross/2)


for n in range(1, 16):
    q = Q(3, 2)
    s = Q(n, 5)
    h = s+4*q
    test("integrated energy", Q(9, 8)+3*s/16 == 3*h/16)
    test("cancellation", 3*h/16+(18+3*s)/16-3*h/8 == 0)
    for x in range(n):
        for y in range(n):
            shift = (y-x) % n
            mat = [[(i+3)*(j+1)+int(i == j) for j in range(n)]
                   for i in range(n)]
            test("partial translation",
                 sum(mat[(x+r) % n][(y+r) % n] for r in range(n))
                 == sum(mat[i][(i+shift) % n] for i in range(n)))


for side in range(2, 15):
    for start in range(side):
        for step in range(1, side):
            hits = sum((start+j) % side+step >= side for j in range(side))
            test("one boundary", hits == step)
    for steps in product(range(4), repeat=3):
        kept = prod(max(0, side-s) for s in steps)
        test("box cut", side**3-kept <= side**2*sum(steps))
    for offsets in product(range(side), repeat=3):
        for axis in range(3):
            moves = sum(offsets[axis+1:])
            test("tree move", moves <= 2*side)
test("frame", Q(1, 2)-3*Q(1, 4)/2 == Q(1, 8))
test("moment power", Q(1, 12)/4-Q(1, 50) == Q(1, 1200))
print(dict(counts))
print(sum(counts.values()), "exact checks passed")
