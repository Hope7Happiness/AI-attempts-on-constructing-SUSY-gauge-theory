#!/usr/bin/env python3
"""Exact checks of the Wilson spin interpolation and its operator order."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

counts = Counter()


def check(name, value):
    if not value:
        raise AssertionError(name)
    counts[name] += 1


def multiply(left, right):
    out = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i+j] += a*b
    return out


def interpolate(x, f):
    # Newton divided differences, coefficients in ascending power order.
    coefficients = list(f)
    for level in range(1, len(x)):
        for j in range(len(x)-1, level-1, -1):
            coefficients[j] = ((coefficients[j]-coefficients[j-1])
                                / (x[j]-x[j-level]))
    poly = [coefficients[-1]]
    for j in reversed(range(len(x)-1)):
        poly = multiply(poly, [-x[j], 1])
        poly[0] += coefficients[j]
    return poly


def basis(beta, y, d):
    # Starting at I_y and I_{y+1}, keep both independent coefficients.
    table = {y: (F(1), F(0)), y+1: (F(0), F(1))}
    for n in range(y, max(1, y-d), -1):
        table[n-1] = tuple(a + 2*n*b/beta for a, b
                           in zip(table[n+1], table[n]))
    for n in range(y+1, y+d):
        table[n+1] = tuple(a - 2*n*b/beta for a, b
                           in zip(table[n-1], table[n]))
    return table


def evalpoly(p, x):
    v = F(0)
    for a in reversed(p):
        v = v*x+a
    return v


for beta, y, d in product(map(F, (4, 9, 64, 125, 10240)), (1, 2, 3, 5, 17, 70, 383), range(1, 7)):
    tab = basis(beta, y, d)
    orders = range(max(1, y-d), y+d+1)
    nodes = [(n*n-y*y)/beta for n in orders]
    check("band", len(orders) <= 2*d+1 and 0 in nodes)
    for n in orders[1:-1]:
        for a, b, c in zip(tab[n-1], tab[n], tab[n+1]):
            check("Bessel recurrence", beta*(a-c) == 2*n*b)
    for n, x in zip(orders, nodes):
        check("Casimir sign", x == (4*F(n-1, 2)*F(n+1, 2)
                                     - 4*F(y-1, 2)*F(y+1, 2))/beta)
        if y+d > beta/8:
            check("large band", 1+abs(x) <= 4*(1+d)**2*(1+y/beta))
            for m, z in zip(orders, nodes):
                if m != n:
                    check("separation", abs(x-z)*32*(1+d) >= 1+y/beta)
        else:
            check("small band", abs(x) <= F(d, 4))
    for channel in (0, 1):
        values = [tab[n][channel] for n in orders]
        p = interpolate(nodes, values)
        check("constant", p[0] == (channel == 0))
        for z, expected in zip(nodes, values):
            check("interpolation", evalpoly(p, z) == expected)
        for n, z in zip(orders, nodes):
            if n != y:
                # Delta^j by its full binomial expansion in t_in,t_out.
                a, b = n*n/beta, y*y/beta
                alt = sum(c*sum(comb(j, k)*a**k*(-b)**(j-k)
                                for k in range(j+1)) for j, c in enumerate(p))
                check("nested commutators", alt == tab[n][channel])
    check("word count", 2*d+1 <= 3**d)


def block(beta, out, width):
    # A finite diagonal convolution. No Bessel hypotheses are used here.
    def eig(label):
        return F(1, (label+1)**2+3)
    rows = []
    for y, d in zip(out, width):
        ns = range(max(1, y-d), y+d+1)
        xs = [(n*n-y*y)/beta for n in ns]
        p = interpolate(xs, [eig(n)/eig(y) for n in ns])
        rows.append([(n, x, p) for n, x in zip(ns, xs)])
    ky = eig(out[0])*eig(out[1])
    mismatch = False
    for (n, x, p), (m, z, q) in product(*rows):
        value = 3*n-5*m+out[0]*out[1]
        lhs = value*eig(n)*eig(m)
        rhs = ky*sum(a*b*x**i*z**j*value for i, a in enumerate(p)
                     for j, b in enumerate(q))
        check("joint kinetic factor", lhs == rhs)
        mismatch |= ky*value*evalpoly(p, -x)*evalpoly(q, -z) != lhs
    check("sign witness", mismatch)


for beta, out, widths in product((F(4), F(19, 2), F(256)), ((1, 2), (3, 3), (14, 9)),
                                 ((1, 2), (3, 1), (0, 3))):
    block(beta, out, widths)

# Leibniz order, with one real generator on a maximal torus.
for u, v, w in product(range(-6, 7), repeat=3):
    check("commutator derivative", (u+v)**2-u*u == v*v+2*u*v)
    check("product rule", (u+v+w)**2-u*u ==
          ((u+w)**2-u*u) + (v*v+2*(u+w)*v))
print(dict(counts))
print("Total", sum(counts.values()))
