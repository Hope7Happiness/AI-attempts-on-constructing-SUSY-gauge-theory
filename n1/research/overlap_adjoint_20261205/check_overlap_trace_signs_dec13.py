"""Trace and conditional overlap signs. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from math import comb
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def trace(x, y):
    return x[0]*y[0]+x[1]*y[1]+2*x[2]*y[2]


def psd(x):
    return min(x[:2]) >= 0 and x[0]*x[1] >= x[2]**2


for K in [F(1), F(3, 2), F(2)]:
    family = []
    for i, j, k in product(range(5), range(5), range(-2, 3)):
        x = (F(i, 4), F(j, 4), F(k, 4))
        if (i+j <= 4*K and psd(x) and psd((1-x[0], 1-x[1], -x[2]))):
            check(trace(x, x) <= K)
            family.append(x)
    mats = [(1, -2, 3), (-2, -2, -1), (0, 2, -1)]
    coeff = [[trace(x, y) for y in mats] for x in family]
    signs = list(product([-1, 1], repeat=3))
    ss = 0
    for z in signs:
        b = [dot(z, a) for a in zip(*mats)]
        val = max(dot(z, a) for a in coeff)
        check(val**2 <= K*trace(b, b))
        ss += trace(b, b)
    check(ss == len(signs)*sum(trace(y, y) for y in mats))
    for theta in [F(1, 7), F(1, 2), F(2)]:
        def test(g):
            return max(dot(g, a)-theta*dot(a, a) for a in coeff)
        vals = [test(z) for z in signs]
        check(min(vals) >= 0)
        for G in product([F(-1), F(-1, 3), F(1, 2), F(1)], repeat=3):
            p = []
            for e in signs:
                z = F(1)
                for h, t in zip(G, e):
                    z *= (1+h*t)/2
                p.append(z)
            check(sum(p) == 1)
            check([dot(p, g) for g in zip(*signs)] == list(G))
            check(test(G) <= dot(p, vals))

# A numerical choice of the finite penalty bound with C1=4.
for l in range(1, 101):
    check(16*4**l*(1+l) <= (96+4**(l-1))**2)
    if l >= 8:
        check(16*4**l*(1+l) <= 16**(l-1))
        check(4*(l+2) < 16*(l+1))
for u, L in product(range(1, 11), range(1, 11)):
    check(4**L*(u+L) <= u*4**L*(1+L))
    for t in [F(1, 4), F(2), F(7, 9)]:
        check(t*(F(4**(L-1))*u/t**2) == F(4**(L-1))*u/t)
print("Overlap trace signs:", checks, "exact checks")
