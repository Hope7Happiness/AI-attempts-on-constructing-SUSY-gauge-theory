"""Exact tests for the absolute summed Wilson two-field bound."""
from fractions import Fraction as Q
from math import comb

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i+j] += u*v
    return out


def evaluate(poly, x):
    y = 0
    for t in reversed(poly):
        y = t+x*y
    return y


# First compute sin(L theta)/sin(theta) in cos(theta) by recurrence.
prev, cur = [], [1]
filters = {}
for ell in range(1, 33):
    square = mul(cur, cur)
    require(not any(square[1::2]))
    filt = [Q(0)]*(2*ell-1)
    for i, c in enumerate(square[::2]):
        for j in range(i+1):
            filt[2*j] += Q(c*(-1)**j*comb(i, j), ell**2)
    filters[ell] = filt
    require(filt[0] == 1 and not any(filt[1::2]))
    for i in range(-21, 22):
        s = Q(i, 21)
        v = evaluate(filt, s)
        require(0 <= v <= 1 and (ell*s)**2*v <= 1)
    nxt = [0]+[2*x for x in cur]
    for j, c in enumerate(prev):
        nxt[j] -= c
    prev, cur = cur, nxt

# gapped signed cyclic stencil. Probe (1-r^j)/z at every basis vector.
for n in (7, 8, 13, 17):
    for sign in (-1, 1):
        def apply(v):
            return [Q(3, 5)*x+Q(1, 6)*((sign if i == 0 else 1)*v[i-1]
                    + (sign if i+1 == n else 1)*v[(i+1) % n])
                    for i, x in enumerate(v)]

        def translate(v):
            return [sign*v[-1]]+v[:-1]

        for k in range(n):
            vec = [int(i == k) for i in range(n)]
            require(translate(apply(vec)) == apply(translate(vec)))
            for ell in (2, 3, 4):
                p = [1]
                for j in (1, 2):
                    p = mul(p, filters[ell])
                    require(p[0] == 1)
                    v = [0]*n
                    for c in reversed(p[1:]):
                        v = [u-c*x for u, x in zip(apply(v), vec, strict=True)]
                    for i in range(n):
                        if min((k-i) % n, (i-k) % n) >= 2*ell*j:
                            require(v[i] == 0)
for level in range(26):
    require(sum(Q(1+i, 4**i) for i in range(level+1)) < 2)
    require(sum(Q((i+1)**2, 2**i) for i in range(level+1)) < 12)
    require(sum(min(1, Q(2**level, 2**(i+1))**4) for i in range(61))
            <= 1+level)
for j in range(1, 23):
    require(sum(Q(1, 2**(4*j*(1+k))) for k in range(31))
            < Q(2, 2**(4*j)))
print(f"Wilson absolute rows: {checks} exact checks passed")
