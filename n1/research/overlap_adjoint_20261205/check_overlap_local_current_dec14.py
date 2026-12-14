"""Exact finite diagnostics for the two-current comparison in issue 305."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

counts = Counter()


def test(label, claim):
    if not claim:
        raise AssertionError((label, counts[label]))
    counts[label] += 1


def circle(s, m):
    # The normal eigenvalue has real part v, imaginary part z.
    v, z = 1 / (1 + s*s), s / (1 + s*s)
    x, y = m+(1-m)*v, (1-m)*z
    b = x*x+y*y
    test("circle", v*v+z*z == v)
    test("mass square", b == v+m*m*(1-v))
    test("probe real part", (1-v)*v-z*z == 0)
    test("probe imaginary part", -y/(b*(1-m)) == -z/b)
    test("probe odds", (z/b)**2 == s*s*(v/b)**2 <= 1/b)
    test("remainder", -s+z/b == -s*m*m*(1-v)/b)
    test("high remainder", (-s+z/b)**2*v**3 <= m**4)
    test("low norm", z*z*m*m <= b*b)
    return v


for i, j, den in product(range(-16, 17), range(1, 8), range(2, 15)):
    m = Q(1, den)
    v = circle(Q(i, j), m)
    d = v/(v+m*m*(1-v))
    w = (1-v)/v
    for k in (1, 2, 4, 11):
        e = w*max(abs(d**k-int(v > m*m)),
                  abs((1-d)**k-int(v <= m*m)))
        test("split at probe", e <= k/(m*m))
        if v > m*m:
            test("upper band", e*v*v <= k*m*m)


# Multiply the original polynomial before dividing by any mass coefficient.
values = [Q(0), Q(1, 10), Q(1, 4), Q(1, 2), Q(4, 5), Q(1)]
for m in (Q(1, 2), Q(1, 3), Q(1, 7)):
    total = Counter()
    for r, spec in enumerate(product(values, repeat=3)):
        density = Q(1+r % 7, 1+r % 5)
        p = [Q(1)]
        for v in spec:
            p = [v*x+(1-v)*y for x, y in zip(p+[0], [0]+p)]
        marks = [(1-v)*prod(spec[:i]+spec[i+1:]) for i, v in enumerate(spec)]
        ds = [v/(v+m*m*(1-v)) for v in spec]
        test("one mark", sum(marks) == p[1])
        test("partition", sum(a*m**(2*k) for k, a in enumerate(p))
             == prod(v+m*m*(1-v) for v in spec))
        forced = sum(a for a, v in zip(marks, spec) if not v)
        test("forced", forced == (p[1] if spec.count(0) == 1 else 0))
        low = sum(a for v, a in zip(spec, marks) if 0 < v <= m*m)
        probe = sum(a*d**2 for a, d in zip(marks, ds))
        rest = sum(a*(1-d)**2 for a, d in zip(marks, ds))
        if p[0]:
            odds = [(1-v)/v for v in spec]
            h = 4*sum(v*(1-v)/(v+m*m*(1-v))**2 for v in spec)
            f = 4*sum(w**3*m**4/(1+m*m*w)**2 for w in odds)
            l = 4*sum(w for w, v in zip(odds, spec) if v <= m*m)
            total['probe norm'] += density*p[0]*h
            total['remainder norm'] += density*p[0]*f
            total['strict norm'] += density*p[0]*l
            test("strict trace", p[0]*l == 4*low)
        else:
            test("singular subtraction", probe == rest-forced == low == 0)
        for key, x in zip(('p0', 'p2', 'forced', 'low', 'probe', 'rest'),
                          (p[0], p[1], forced, low, probe, rest)):
            total[key] += density*x
    p0, p2 = total['p0'], total['p2']
    test("joint unconditioned", 0 < total['forced'] < p2 and p0 > 0)
    test("joint regular part", total['probe norm']/(4*p0)
         == (p2/p0)*(total['probe']/p2))
    test("joint subtraction", total['remainder norm']/(4*p0)
         == (p2/p0)*((total['rest']-total['forced'])/p2))
    test("joint strict trace", total['strict norm'] == 4*total['low'])


def expect(seq):
    return sum(seq, Q(0))/len(seq)


def shifts(row):
    return [row[j:]+row[:j] for j in range(len(row))]


# Scalar site blocks, rank one. Translate both the projector and a correlated
# clover. Keep deterministic tests tied to the original sites throughout.
for size, seed in product(range(2, 9), range(1, 9)):
    u = [Q(((j*seed+3) % 7)-3, seed+1) for j in range(size)]
    if not any(u):
        u[0] = Q(1)
    norm = sum(x*x for x in u)
    f = [Q((7*j+seed) % 11, 2) for j in range(size)]
    ensemble = list(zip(shifts(u), shifts(f)))
    fourth = expect([x**4 for x in f])
    scale = Q(3*seed+1, 3)
    full = []
    for x in range(size):
        row = []
        for y in range(size):
            test_x, test_y = Q(x+1, size), Q(size-y, size)
            matrix, lhs, mixed = [], [], []
            for a, c in ensemble:
                left, right = c[x]*test_x, c[y]*test_y
                proj = a[x]*a[y]/norm
                matrix.append((scale*proj)**2)
                lhs.append(abs(left*scale*proj*right))
                mixed.append((left*right)**2*a[x]**2/norm)
                test("projection", proj**2 == (a[x]**2/norm)*(a[y]**2/norm))
            b2 = expect(lhs)**2
            test("mixed fourth", b2 <= fourth*expect(matrix))
            test("fixed pair", b2 <= expect(mixed)*scale**2/size)
            row.append(b2)
        test("fixed endpoint", sum(row) <= fourth*scale**2/size)
        full.append(row)
    for col in zip(*full):
        test("opposite endpoint", sum(col) <= fourth*scale**2/size)
    for a, c in ensemble:
        lhs = sum(abs(c[x]*a[x]*scale*a[y]*c[y]/norm)
                  for x, y in product(range(size), repeat=2))
        test("position", lhs*lhs <= scale**2*sum(x*x for x in c)**2)
    for t in range(1, 16):
        tail = expect([x**4*int(x*x >= t) for x in f])
        mixed = expect([x**4*z*z/norm for x, z in zip(f, u)])
        test("tail and rank", mixed <= Q(t*t, size)+tail)


for b, c, r in product(range(2, 20), range(1, 9), range(1, 9)):
    g2, v, h = Q(4, b), 81*c, Q(r, 7)+11000
    test("position constant",
         48/g2*2*(h*c+2)/b/v**2 == 24*(h/81+Q(2, v))/v)
    test("contact", 48/g2*2*h*c/b/v**2 == 24*h/(81*v))
    # r plays the role of log beta for this algebraic test.
    t2, u2, q2 = Q(1, b), Q(r, b), Q(r*r, b)
    test("band cost", u2**2/t2 == q2 and t2**2/u2 <= q2)
    test("geometric", sum(t2**2/(4**i*u2) for i in range(c))
         <= Q(4, 3)*t2**2/u2)
    for t in (Q(0), Q(b, 4), Q(b), Q(4*b)):
        x = Q(4*b*(r-1), 7)
        test("layer integral", x*x*int(x >= t)
             == t*x*int(x >= t)+x*max(Q(0), x-t))
test("clover power", Q(221, 220)-1 == 2*Q(1, 440))
print(dict(counts))
print(sum(counts.values()), "exact checks passed")
