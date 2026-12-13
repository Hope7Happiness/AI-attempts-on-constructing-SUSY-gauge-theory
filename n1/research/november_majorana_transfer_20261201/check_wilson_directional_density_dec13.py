"""Exact diagnostics for the directional Wilson small-ball estimate."""
from fractions import Fraction as Q
from itertools import product
from math import comb

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def dot(x, y):
    return sum(u * v for u, v in zip(x, y, strict=True))


def cross(x, y):
    return tuple(x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3))


def rotation(q, v):
    t, *u = q
    return tuple((2*t*t - 1)*x + 2*dot(u, v)*a + 2*t*b
                 for x, a, b in zip(v, u, cross(u, v), strict=True))


def chart(z):
    s = dot(z, z)
    return ((1-s)/(1+s), *(2*x/(1+s) for x in z))


def moved(q, v):
    return 2*(1-dot(rotation(q, v), v))


for i, j in product(range(-16, 17), repeat=2):
    z = Q(i, 128), Q(j, 128), Q(0)
    s = dot(z, z)
    if s > Q(1, 64):
        continue
    q = chart(z)
    require(dot(q, q) == 1)
    v = rotation(q, (0, 0, 1))
    require(dot(v, v) == 1 and v[2] == 1-8*s/(1+s)**2)
    require((q[0]-1)**2 + sum((u-2*x)**2 for u, x in
                               zip(q[1:], z, strict=True)) == 4*s*s/(1+s))
    require(4*(1-s) >= (1+s)**3)
require(2*Q(1, 16)**2 <= Q(1, 64))
require((1+2*Q(1, 16)**2)**24 < 2)
require(144*Q(1, 12)**2 == 1 and 144//4 == 36)

# P_n(2t-1) on [0,1], stored as coefficients of ascending powers.
polys = [[(-1)**(n-k)*comb(n, k)*comb(n+k, k) for k in range(n+1)]
         for n in range(49)]
for a in (Q(1), Q(1, 2)):
    kernel = [Q() for _ in range(49)]
    for n, p in enumerate(polys):
        value = sum(c*a**j for j, c in enumerate(p))
        require(abs(value) <= 1)
        for k, c in enumerate(p):
            kernel[k] += (2*n+1)*value*c
    for m in range(49):
        require(sum(c/(k+m+1) for k, c in enumerate(kernel)) == a**m)
require(sum(2*n+1 for n in range(49)) == 49**2)

units = [chart((Q(i, 2), Q(j, 2)) + (Q(0),)) for i, j in
         product(range(-2, 3), repeat=2)]
directions = [rotation(q, (0, 0, 1)) for q in units[::3]]
for q, p in product(units, repeat=2):
    u = q[1:]
    if dot(u, u) < dot(p[1:], p[1:]):
        continue
    axis = u if any(u) else (1, 0, 0)
    for v in directions:
        delta2 = max(moved(q, v), moved(p, v))
        require(moved(q, v) == 4*(dot(u, u)-dot(u, v)**2))
        require(2*(dot(axis, axis)-dot(rotation(p, axis), axis))
                <= 9*delta2*dot(axis, axis))

for side in range(2, 101):
    excess = side**3*(3*side-4)
    require(4*(side-1)*side**3-side**4 == excess >= 16)
    require(32*(side-1) <= 1024*side**2)
    require(8*(32*(side-1)+2) <= 256*side**2)
require(Q(9, 4)*16**2 == Q(9, 16)*1024)
require(17*9**16 < 16**16 and 18*9 < 17*16)
require(3**3*(3*3-4) == 135 and 1024*3**6 == 746496)
for p in (16, 135):
    for i in range(1, 2*p):
        k = Q(i, 2)
        require(1+k/(p-k) == p/(p-k))
print(f"Wilson directional density: {checks} exact checks passed")
