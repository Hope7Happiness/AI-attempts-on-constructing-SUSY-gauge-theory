"""Exact finite checks for the two-ended block comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

hits = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def dot(x, y):
    return sum(i*j for i, j in zip(x, y, strict=True))


def mul(x, y):
    return tuple(i*j for i, j in zip(x, y, strict=True))


def transpose(x):
    return tuple(zip(*x, strict=True))


def mm(x, y):
    return tuple(tuple(dot(u, v) for v in transpose(y)) for u in x)


def sub(x, y):
    return tuple(tuple(i-j for i, j in zip(u, v, strict=True))
                 for u, v in zip(x, y, strict=True))


def trace(x):
    return sum(u[i] for i, u in enumerate(x))


def sq(x):
    return sum(dot(r, r) for r in x)


for r in range(1, 32):
    spectrum = tuple(F(i-3, r+6) for i in range(8))
    a, b, w, z = (tuple(F((i*i+c*r+2*i*c) % 13 - 6, c+1)
                        for i in range(8)) for c in range(1, 5))
    e = tuple(i-j for i, j in zip(a, mul(spectrum, w)))
    f = tuple(i-j for i, j in zip(b, mul(spectrum, z)))
    for t in range(5):
        p = tuple(int(abs(v) <= F(t, r+6)) for v in spectrum)
        inv = tuple(0 if cut else 1/v for cut, v in zip(p, spectrum))
        good = dot(a, z)+dot(w, b)-dot(w, mul(spectrum, z))
        lost = dot(a, mul(p, z))+dot(w, mul(p, b))-dot(w, mul(p, mul(spectrum, z)))
        check("both ends", dot(a, mul(inv, b)) == good+dot(e, mul(inv, f))-lost)
        check("cut identity", mul(inv, spectrum) == tuple(1-i for i in p))
        check("zero retained", inv[3] == 0 and p[3] == 1)

# Charge-compatible real blocks with two distinct singular values.
for t, r in product(range(6), range(1, 10)):
    rotation = ((F(3, 5), F(-4, 5)), (F(4, 5), F(3, 5)))
    diag = ((F(r, r+2) if t < 3 else 0, 0), (0, F(3, r) if t < 5 else 0))
    kernel = mm(mm(rotation, diag), transpose(rotation))
    charge = ((0, -1), (1, 0))
    # Distinct lattice positions, two spin slots per site and the actual minus sign.
    contact = (1-F(1, 3))/2
    pair = tuple(tuple(-(contact*(i//2 == j//2)+kernel[i//2][j//2]/F(3))
                       *charge[i % 2][j % 2] for j in range(4)) for i in range(4))
    check("skew covariance", all(pair[i][j] == -pair[j][i]
                                for i, j in product(range(4), repeat=2)))
    check("contact Pfaffian", pair[0][1]*pair[2][3]-pair[0][2]*pair[1][3]
          +pair[0][3]*pair[1][2] == (contact+diag[0][0]/F(3))*(contact+diag[1][1]/F(3)))

# Three-frames in six real dimensions, chosen independently on the two ends.
frames = []
for r in range(7):
    c, s = F(1-r*r, 1+r*r), F(2*r, 1+r*r)
    frames.append(tuple(tuple((c if j < 3 else s)*int((j+r) % 3 == i)
                              for i in range(3)) for j in range(6)))
for u, v in product(frames, repeat=2):
    check("frame trace", 2*(3-trace(mm(transpose(u), v))) == sq(sub(u, v)))
    for i, j in product(frames, repeat=2):
        g = mm(j, transpose(i))
        hop = transpose(sub(v, u))
        ident = tuple(tuple(int(k == l) for k in range(6)) for l in range(6))
        color = trace(mm(mm(transpose(i), u), mm(hop, j)))
        check("rectangular trace", color == -sq(hop)/2 +
              trace(mm(mm(hop, sub(g, ident)), u)))
        proj = sub(ident, mm(i, transpose(i)))
        check("missing frame", sq(mm(proj, u)) <= sq(sub(i, u)))

# Signed proper permutations average a single color error to its scalar part.
rotations = []
for perm in permutations(range(3)):
    parity = (-1)**sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
    for signs in product((-1, 1), repeat=3):
        if parity*prod(signs) == 1:
            rotations.append(tuple(tuple(signs[i]*int(perm[i] == j) for j in range(3))
                                   for i in range(3)))
for r in range(21):
    matrix = tuple(tuple((i*r+j*j-1) % 9 for j in range(3)) for i in range(3))
    images = [mm(mm(g, matrix), transpose(g)) for g in rotations]
    for i, j in product(range(3), repeat=2):
        check("linear color", sum(m[i][j] for m in images) == 8*(i == j)*trace(matrix))

# Ternary supports with signs, nonconstant paths and a nonlocal projection.
for a in (1, 3, 9):
    n = 4*a
    for offset in range(a):
        cols = [tuple(((-1)**((y+d)//n+d) if (d := (k-y) % n) < a else 0)
                      for k in range(n)) for y in range(offset, n, a)]
        for i, j in product(range(4), repeat=2):
            check("partition", dot(cols[i], cols[j]) == a*(i == j))
        for r in range(1, 38):
            v = tuple((k*r+1) % 7-3 for k in range(n))
            rows = [tuple(((k*r+2) % 5-2)*c for k, c in enumerate(col)) for col in cols]
            check("class projection", sum(dot(v, u)**2 for u in rows)**2 <=
                  dot(v, v)**2*sum(dot(u, u)**2 for u in rows))

for a, r, d in product((1, 3, 9, 27), range(1, 24), range(41)):
    L = a+d
    b = F(a, L)**3
    u = F(1, a*r)
    check("longest edge", (L*u)**2*b <= (a*u)**2)
    check("variance trace", (L*u*b)**2 <= (L*u)**2*b)
    check("dyadic", sum(F(a**3)*u*u*F(1, a*2**k) for k in range(r)) <= 2*(a*u)**2)
    check("propagated contact", (1-F(1, a))/6+F(1, 3) == (1-F(1, 3*a))/2)
for h, r in product(range(1, 12), range(1, 20)):
    q = F(1, r)
    eps, cut = q**(h+3), q**4
    check("threshold", cut**3 == eps**4/cut**h)
    if h >= 2:
        check("higher moment", eps**4*(1+cut**-2)*(1+cut**-1)**max(0, h-2)
          <= 2**h*eps**4*(1+cut**-h))
print(dict(hits))
print(sum(hits.values()), "exact checks passed")
