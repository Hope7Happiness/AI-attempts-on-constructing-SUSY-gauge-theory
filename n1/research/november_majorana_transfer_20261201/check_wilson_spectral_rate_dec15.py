"""Finite exact checks of the Wilson spectral comparison for #270."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

counts = Counter()


def test(label, value):
    if not value:
        raise AssertionError((label, counts[label]))
    counts[label] += 1


for i in range(41):
    t = Q(i, 80)
    x = 4*t/(1-t*t)
    a = x*x
    h = x*2*(1+t*t)/(1-t*t)
    r = (1+t*t)/(2*(1-t*t))
    d, f, l = 1+a/2, -2*x, -(1+a/4)*x/2
    test("similarity", r*f == l/r and 1 <= 2*r <= 2)
    test("determinant", d*d-f*l == 1)
    test("two poles", (d+h/2)*(d-h/2) == 1 and d > h/2)
    for direction, fermion in product((-1, 1), range(1, 18)):
        y = (d+direction*h/2)*Q(fermion, 7)
        s = y/(1+y)
        test("spectral variable", 0 < s < 1 and s == 1-1/(1+y))
        test("opposite orientation", 1-s == (1/y)/(1+1/y))
        test("substitution", s/(1+y)-(1-s)*y/(1+y) == s-y/(1+y))


def cosh2(w, b, other):
    return ((w+b)**2+1+2*w-w*w+other)/(w+b)


for mass in (-Q(1, 2592), Q(0), Q(1, 2592)):
    for i, j in product(range(11), repeat=2):
        wi, wj = Q(i, 5), Q(j, 5)
        b = 1+mass+wi+wj
        other = 2*wi-wi*wi+2*wj-wj*wj
        derivative = b*b+2*b-1-other
        test("uniform monotonicity", derivative >= 2+4*mass+mass*mass > 1)
        for k, n in product(range(5), range(1, 6)):
            w, h = Q(k, 5), Q(n, 5)
            test("dispersion difference",
                 (cosh2(w+h, b, other)-cosh2(w, b, other))*(w+b)*(w+h+b)
                 == h*derivative)


# Independent choices of rows in the two parities on finite transfer spectra.
for period, n, seed in product((3, 6, 9), range(2, 6), range(9)):
    lam = [Q(1+(5*i+seed) % 9, 10) for i in range(2*n)]
    prob = [z**period for z in lam]
    z0 = sum(prob)
    prob = [z/z0 for z in prob]
    sector = [sum(prob[k::2]) for k in (0, 1)]
    heavy = int(sector[1] > sector[0])
    total, via_pair = Counter(), Counter()
    for i, j in product(range(2*n), repeat=2):
        if (i-j) % 2 == 0:
            continue
        amp = Q(1+(i*i+3*j+seed) % 7, 8)**2
        sign = i % 2
        rate = lam[i]/lam[j]
        direct = prob[i]*amp/sector[sign]
        adj = prob[j]*amp/sector[1-sign]
        test("parity reflection", adj ==
             direct*sector[sign]/sector[1-sign]/rate**period)
        if rate**period <= sector[sign]/(2**period*sector[1-sign]):
            test("negative tail", 2**period*direct <= adj)
        if sign == heavy and rate <= Q(1, 2):
            test("dominant parity", 2**period*direct <= adj)
        total[rate] += (prob[i]+prob[j])*amp
        via_pair[rate] += direct*sector[sign]
        via_pair[1/(lam[j]/lam[i])] += adj*sector[1-sign]
    for cut in sorted(total):
        test("combined cuts", sum(t for r, t in total.items() if r <= cut)
             == sum(t for r, t in via_pair.items() if r <= cut))


# Recovering either order from a combined cumulative estimate.
for a, b, c, d in product(range(8), repeat=4):
    # Positive interval: direct a, adjoint leakage b, free mass c.
    # d bounds the cumulative error at each of the endpoints.
    if abs(a+b-c) <= 2*d:
        test("adjoint leakage", abs(a-c) <= 2*d+b)
    test("reverse edge", (a+b)**4 <= 8*(a**4+b**4))


for step in (1, 2):
    test("log powers", Q(3*step, 2)-3*Q(1, 48)
         == (Q(23, 16) if step == 1 else Q(47, 16)))
    test("balance powers", (8+step-step)*Q(3, 2) == 12)
for power, degree in ((Q(3, 32), 3), (Q(1, 4), 10)):
    test("spectral cuts", power-degree*Q(1, 48) > Q(1, 48))
test("time power", Q(1, 200) < Q(1, 192) < Q(1, 64))
test("root power", Q(1, 350) < Q(1, 336))
for j, k, a, b in product(range(-4, 5), repeat=4):
    y, z = Q(j, 4), Q(k, 4)
    eps = Q(1, 32)
    v, w = eps*a/4, eps*b/4
    test("product control", abs((y+v)*(z+w)-y*z) <= 2*eps+eps*eps)
    # Two independent signed products, and their perturbed difference.
    test("determinant", abs(((y+v)*(z+w)-(z-w)*(y-v))-(y*z-z*y))
         <= 4*eps+2*eps*eps)

print(dict(counts))
print(sum(counts.values()), "exact checks passed")
