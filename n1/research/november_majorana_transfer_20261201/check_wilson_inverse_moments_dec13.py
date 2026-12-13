"""Exact Wilson checks for weighted eigenrows and two-sided inverses."""
from fractions import Fraction as Q
from itertools import product

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c, strict=True)) for c in zip(*b)]
            for r in a]


def diff(a, b):
    return [[x-y for x, y in zip(u, v, strict=True)]
            for u, v in zip(a, b, strict=True)]


def norm2(a):
    return sum(x*x for x in a)


identity = [[1, 0], [0, 1]]
for x, y in product((-3, -1, Q(1, 17), 1, 5), repeat=2):
    a = [[x, 0], [0, y]]
    g = [[1/Q(x), 0], [0, 1/Q(y)]]
    for i, j, k, l in product((-2, 0, 1), repeat=4):
        b = [[i, j], [k, l]]
        residual = diff(mul(a, b), identity)
        error = diff(g, b)
        require(error == diff(mul(list(zip(*residual)), mul(g, residual)),
                              mul(list(zip(*b)), residual)))
        for r, t in enumerate((x, y)):
            require(t*t*norm2(error[r]) == norm2(residual[r]))
            require(norm2(residual[r]) <= 2+2*t*t*norm2(b[r]))
        gram = mul(error, list(zip(*error)))
        off = gram[0][1]
        det = gram[0][0]*gram[1][1]-off**2
        require(0 <= det <= gram[0][0]*gram[1][1])
        # p=1. The squared trace norm is tr(gram)+2 sqrt(det).
        require(det == (error[0][0]*error[1][1]-error[0][1]*error[1][0])**2)

for den in range(1, 26):
    for num in range(den, 2*den):
        p = Q(num, den)
        require(4*(1-p/2)+p-p == 4-2*p > 0)
        require(4*(1-p/2)+p == 4-p)
        require(2*(2-p) == 4-2*p)
        require(p*(4/p-2) == 4-2*p)
        # q=2^(-den), exact primitives on [0,q^2] and [q^2,q].
        low = Q(1, 2**(4*den-2*num))
        high = Q(1, 2**(4*den-num))
        require(0 < high <= low)
        require(p/(2-p)*low + low-high <= 2/(2-p)*low)
for n in range(1, 61):
    q = Q(1, 2**n)
    spec = [q*q/2, q*q, 2*q*q, q, q+q*q, Q(1)]
    for k in (1, 2):
        bound = sum(t**(-k) for t in spec if t <= q)
        endpoints = sorted({t for t in spec if t <= q} | {q})
        integral = sum(t <= q for t in spec)/q**k
        for u, v in zip(endpoints, endpoints[1:]):
            integral += sum(t <= u for t in spec)*(u**(-k)-v**(-k))
        require(bound == integral)
    require(sum((j+1)**2*Q(1, 2**j) for j in range(n)) < 12)
    require(sum((j+1)*Q(1, 2**j) for j in range(n)) < 4)
print(f"Wilson inverse moments: {checks} exact checks passed")
