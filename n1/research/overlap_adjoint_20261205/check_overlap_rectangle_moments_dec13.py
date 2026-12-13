"""Exact finite diagnostics for the translated rectangle and moment estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(name, value):
    if not value:
        raise ArithmeticError(name)
    counts[name] += 1


def mul(q, p):
    a, b, c, d = q
    e, f, g, h = p
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)


def star(q):
    a, b, c, d = q
    return (a, -b, -c, -d)


def norm2(q):
    return sum(t*t for t in q)


def chord2(q):
    return 2*(1-q[0])


one = (1, 0, 0, 0)
units = ((F(3, 5), F(4, 5), 0, 0), (F(5, 13), 0, F(12, 13), 0),
         (F(7, 25), 0, 0, F(24, 25)), (F(1, 2),)*4)
check('noncommuting', mul(units[0], units[1]) != mul(units[1], units[0]))
for q, p in product(units, repeat=2):
    check('unit', norm2(mul(q, p)) == 1)
    check('adjoint', 4*(1-q[0]**2) <= 4*chord2(q))
    check('base', chord2(mul(star(p), mul(q, p))) == chord2(q))


def edge(i, j, axis):
    return units[(i*i + 2*j + i*j + 3*axis) % 4]


def run(x, y, axis, length, n):
    q = one
    for _ in range(length):
        q = mul(q, edge(x % n, y % n, axis))
        x += 1-axis
        y += axis
    return q


def rect(x, y, d, l, n):
    bottom = run(x, y, 0, d, n)
    right = run(x+d, y, 1, l, n)
    top = run(x, y+l, 0, d, n)
    left = run(x, y, 1, l, n)
    return mul(mul(bottom, right), star(mul(left, top)))


for n in (2, 3, 5):
    for d, l in product((1, 2, n+1), (1, 3, n+2)):
        if d == 1:
            continue
        left_sum = right_sum = total = 0
        for x, y in product(range(n), repeat=2):
            a = d//2
            q = rect(x, y, d, l, n)
            left = rect(x, y, a, l, n)
            right = rect(x+a, y, d-a, l, n)
            base = run(x, y, 0, a, n)
            r = mul(mul(base, right), star(base))
            check('ordered split', q == mul(r, left))
            check('color sign', norm2(q) == 1)
            left_sum += chord2(left)
            right_sum += chord2(right)
            total += chord2(q)
        check('translate', right_sum == sum(
            chord2(rect(x, y, d-a, l, n)) for x, y in product(range(n), repeat=2)))
        check('triangle', total <= left_sum+right_sum
              or (total-left_sum-right_sum)**2 <= 4*left_sum*right_sum)


for H in (1, 2, 4, 8, 16):
    for d, l in product(range(1, 44), repeat=2):
        m = ((d+H-1)//H)*((l+H-1)//H)
        check('tiles', H*H*m <= (H+d)*(H+l) and d*l <= H*H*m)

for d in range(1, 26):
    values = [F((x*x+2*d*x+3) % (4*d+1), d) for x in range(3*d)]
    points = sorted(set(values + [0, 4]))
    integrated = sum((v-u)*sum(y for y in values if y >= v)
                     for u, v in zip(points, points[1:]))
    check('fourth', integrated == sum(y*y for y in values))
    for t in points:
        check('tail', sum(y*y for y in values if y >= t) <=
              4*sum(y for y in values if y >= t))

s = F(221, 220)
sigma = 1+F(1, 440)
check('pressure', 1 < sigma < s)
check('fourth exponent', sigma+1 == 2+F(1, 440))
check('square root', (sigma+1)/2 == 1+F(1, 880))
for j in range(1, 80):
    check('dyadic', sum(2**k for k in range(j)) < 2*2**(j-1))
print('Overlap rectangle moments:', sum(counts.values()), 'exact checks passed')
