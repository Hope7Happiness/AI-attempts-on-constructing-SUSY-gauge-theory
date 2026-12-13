"""Weighted absolute position sums and finite-range spectral comparisons."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def mul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def minus(a, b):
    return [(a[i] if i < len(a) else 0)-(b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def eval_poly(a, z):
    acc = 0
    for x in reversed(a):
        acc = acc*z+x
    return acc


# Polynomial variable here is z/16. Double via cos^2(L theta).
r = {1: [Q(1)]}
p = {1: []}
for ell in (1, 2, 4, 8):
    r[2*ell] = mul(r[ell], minus([1], [0, 0]+[ell**2*x for x in r[ell]]))
    p[2*ell] = minus([1], r[2*ell])[1:]
    pieces = (minus(p[2*ell], p[ell]), mul(p[ell], r[ell]))
    for f in pieces:
        require(len(f) <= 4*ell+1)
        for i in range(-60, 61):
            x = Q(i, 60)
            require(abs(eval_poly(f, x))*(1+ell*abs(x))**3 <= 16*ell)

# Local compression in a signed stencil, including periodic wraparound.
for n in (18, 29):
    for ell in (1, 2):
        cells = {i for i in range(n) if min(i, n-i) <= 4*ell}
        def step(v, allowed):
            return [((3*v[i] + (-1 if i == n-1 else 1)*v[(i+1) % n]
                      + (-1 if i == 0 else 1)*v[i-1]) / 6 if i in allowed
                     else Q(0)) for i in range(n)]
        for start in range(n):
            a = [Q(int(i == start)) for i in range(n)]
            b = [a[i] if i in cells else Q(0) for i in range(n)]
            for _ in range(4*ell+1):
                require(a[0] == b[0])
                a = step(a, range(n))
                b = step(b, cells)

for n in range(2, 13):
    w = [Q((i*3+n) % 7, 3) for i in range(n)]
    weights = sum(x*x for x in w)
    a = [[Q((j-i)*((i+j)%5-1), 8) for j in range(n)] for i in range(n)]
    cost = sum(abs(a[i][j])*w[i]*w[j] for i, j in combinations(range(n), 2))

    def pf(s):
        if not s:
            return 1
        return sum((-1)**(j+1)*a[s[0]][s[j]]*pf(s[1:j]+s[j+1:])
                   for j in range(1, len(s)))

    for k in range(n//2+1):
        wk = first = Q(0)
        for s in combinations(range(n), 2*k):
            t = Q(1)
            for i in s:
                t *= w[i]
            wk += t*t
            first += t*abs(pf(s))
        require(wk*factorial(2*k) <= weights**(2*k))
        require(first*factorial(k) <= cost**k)
        require(factorial(2*k) >= factorial(k)**2)
        require(sum(cost**j*weights**(k-j)/(factorial(j)*factorial(k-j))
                    for j in range(k+1)) == (cost+weights)**k/factorial(k))
for n in range(1, 75):
    a = Q(1, 36*3**n)
    for m in (1, 3, 9):
        require((a**5*(m/a)**4)**m == (a*m**4)**m)
    require(sum(Q((j+1)**2, 2**j) for j in range(n)) < 12)
    require(sum(4**j for j in range(n)) < 4**n)
print(f"Wilson all position orders: {checks} exact checks passed")
