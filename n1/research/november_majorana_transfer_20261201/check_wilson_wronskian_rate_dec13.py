"""Exact finite diagnostics for the original two-sector transfer identities."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb

count = 0


def check(test):
    global count
    assert test
    count += 1


def sh(x):
    return (x - 1 / x) / 2


def diff(values, t, order=1):
    return sum((-1)**i * comb(order, i) * values[t+order-2*i]
               for i in range(order+1)) / Q(2**order)


def test(period, raw):
    # The label x is exp(E). Repeated and zero transition energies are allowed.
    mu = defaultdict(Q)
    for x, w in raw:
        mu[x] += w
    reflected = {1 / x: w for x, w in mu.items()}
    assert all(isinstance(x, Q) and x > 0 for x in mu)

    def factor(x, t):
        return x**(-t) / (1 + x**(-period))

    def value(measure, t):
        return sum(w * factor(x, t) for x, w in measure.items())

    plus, minus = ([value(q, t) for t in range(period+1)] for q in (mu, reflected))
    f = [a*b for a, b in zip(plus, minus)]
    c1 = [a-b for a, b in zip(plus, minus)]
    c2 = [a+b for a, b in zip(plus, minus)]
    w = {t: c1[t]*diff(c1, t) - c2[t]*diff(c2, t) for t in range(1, period)}
    occupied = any(x*y != 1 for x in mu for y in reflected if mu[x]*reflected[y])
    for t in range(1, period):
        check(plus[t] == minus[period-t])
        check(w[t] == -w[period-t])
        check(w[t] == -2*(plus[t]*diff(minus, t)+minus[t]*diff(plus, t)))
        check(plus[t]**2 <= plus[t-1]*plus[t+1])
        if 2*t == period:
            check(w[t] == 0)
    for t in range(4, (period+1)//2):
        check(w[t] >= 0 and (w[t] > 0) == occupied)
        direct = folded = common = Q(0)
        derivatives = [Q(0)] * 4
        for (x, a), (y, b) in product(mu.items(), reflected.items()):
            z = x*y
            pair = a*b*factor(x, t)*factor(y, t)
            image = z**(2*t-period)
            check(pair*image == a*b*factor(1/y, t)*factor(1/x, t))
            energy = sh(x) + sh(y)
            term = energy*(1-image)*pair
            check(term >= 0)
            direct += term
            if z == 1:
                check(energy == 0)
            if x > 1 and y > 1:
                edge = min(x, y)
                check(term >= (2*sh(edge)*(1-edge**(-2))*a*b*z**(-t)/4))
            if z <= 1:
                continue
            folded += 2*term
            check(sh(z)/energy == (z+1)/(x+y))
            common += 2*term*(z+1)/(x+y)
            for j in range(4):
                mult = (1+image)/(1-image) if j % 2 else 1
                derivatives[j] += 2*term*(-sh(z))**j*mult
        check(direct == folded == w[t])
        check(common == -2*diff(f, t))
        for j, val in enumerate(derivatives):
            check(val == diff(w, t, j))


for N in (13, 14, 21, 24, 36, 39):
    for i in range(1, 7):
        x = Q(i+1, i)
        y = Q(2*i+3, i+2)
        for atoms in (
                [(Q(1), Q(1))],
                [(x, Q(2))],
                [(x, Q(3)), (1/x, Q(4))],
                [(x, Q(i)), (x, Q(1, i)), (1/y, Q(3)), (Q(1), Q(5, 3))],
                [(1/x, Q(1)), (1/y, Q(i)), (y, Q(1, i)), (x, Q(4)), (Q(1), Q(1))]):
            test(N, atoms)
print("Wilson Wronskian rational checks passed:", count)
