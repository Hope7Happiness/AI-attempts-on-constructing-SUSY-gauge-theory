"""Finite rational checks for localized Wilson source comparisons."""
from fractions import Fraction as Q
from itertools import product
from math import prod

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def wedge(f, h):
    z = [0]*len(f)
    for i, a in enumerate(f):
        if not a:
            continue
        for j, b in enumerate(h):
            if i & j or not b:
                continue
            inv = sum((j >> (k+1)).bit_count() for k in range(i.bit_length()) if i >> k & 1)
            z[i+j] += (-1)**inv*a*b
    return z


def norm2(f, t=1):
    return sum(t**i.bit_count()*a*a for i, a in enumerate(f))


def scale(f, w):
    return [a*prod(x for k, x in enumerate(w) if i >> k & 1) for i, a in enumerate(f)]


def substitute(f, rows):
    n = len(rows[0])
    out = [0]*n
    for i, a in enumerate(f):
        word = [a]+[0]*(n-1)
        for k, row in enumerate(rows):
            if i >> k & 1:
                word = wedge(word, row)
        out = [x+y for x, y in zip(out, word, strict=True)]
    return out


def row(v):
    out = [0]*(1 << len(v))
    for k, x in enumerate(v):
        out[1 << k] = x
    return out


for seed in range(45):
    f = [(13*i+7*seed+i*i*seed) % 19-9 for i in range(8)]
    h = [(11*i+i*seed+seed**2) % 13-6 for i in range(8)]
    require(norm2(wedge(f, h)) <= norm2(f, 2)*norm2(h, 2))
    for w in product((0, -2, Q(1, 3), Q(1, 2)), repeat=3):
        t = Q(1, 2)
        scaled = scale(f, w)
        require(norm2(scaled, 2) <= norm2(f, t)*prod(max(1, 2*x*x/t) for x in w))
    u = ((Q(3, 5), Q(4, 5), 0, 0), (0, 0, Q(3, 5), -Q(4, 5)),
         (Q(2, 5), -Q(3, 10), 0, 0))
    for w in ((-1, 0, 4), (2, 3, 1), (0, 1, 0)):
        g = substitute(scale(f, w), list(map(row, u)))
        direct = substitute(f, [row([x*v for v in vec]) for x, vec in zip(w, u, strict=True)])
        require(g == direct)
        require(norm2(g) <= norm2(scale(f, w)))

# A signed permutation times a positive diagonal has exactly known singular values.
for n in range(2, 18):
    for seed in range(1, 25):
        s = [(i*i+seed*(i+1)) % 17 for i in range(n)]
        w = [((seed*i+3) % 11)-5 for i in range(n)]
        total = 0
        for j in range(n):
            r = [(i+j) % n for i in range(n)]
            l = [(x+seed) % n for x in r]
            val = sum(abs(w[x]*w[y])*v for x, y, v in zip(l, r, s, strict=True))
            left = sum(w[x]**2*v for x, v in zip(l, s, strict=True))
            right = sum(w[x]**2*v for x, v in zip(r, s, strict=True))
            require(val**2 <= left*right)
            total += val
        require(total <= sum(s)*sum(x*x for x in w))
print(f"Wilson localized sources: {checks} exact checks passed")
