"""Exact finite checks for the isolated neutral source estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import Matrix, eye, kronecker_product

counts = Counter()


def ck(name, ok):
    assert ok, name
    counts[name] += 1


for x in range(1, 10):
    for a, b in product([F(0), F(1, 3), F(3, 5), F(1)], repeat=2):
        for width in (3, 9, 27):
            m = F(2, width+1)
            k = m*a*b*x
            C = kronecker_product(Matrix([[0, k], [-k, 0]]), eye(2))
            ck("chiral skew", C.T == -C)
            ck("paired slots", C.T*C == eye(4)*k**2)
            ck("contact", (eye(4)+C).det() == (1+k**2)**2)
            ck("inverse weight", k**2 == m*m*a*a*b*b*(1/F(1, 1+x*x)-1))

for n in range(3, 22):
    for r in range(4):
        slots = [1+(i*i+i*r) % n for i in range(n)]
        ell = [F(4*x, sum(slots)) for x in slots]
        for shift in range(n):
            both = [(ell[i], ell[(i+shift) % n]) for i in range(n)]
            ck("two endpoints", sum((u+v)/2 for u, v in both) == 4)
            ck("square product", sum(u*v for u, v in both) <= sum(u*u for u in ell))
            ck("coincidence", (shift != 0) or sum(u*v for u, v in both) == sum(u*u for u in ell))
            ck("trace", n*sum(u*u for u in ell) >= 16)

for j in range(1, 49):
    V = 2**(16*j)
    L = 2**(2*j)
    beta = 16*j
    scale = F(2**j, beta*V)
    for k in range(1, 13):
        s = scale/k
        ck("terminal factor", max(s, scale)**2/s**2 == k*k)
        ck("tail", F(1, k**6) == (s/scale)**6)
        ck("cofactor moment", F(1, V**2)/scale**2 == F(beta**2, L))
        ck("above cutoff", F(beta, V)*2**(12*j) == F(beta, 2**(4*j)))
        ck("profile gain", F(beta**2 * L, V**2)/scale**2 == beta**4)

for u in product([F(0), F(1, 2), F(7, 8), F(1)], repeat=3):
    vol = 5
    m2 = F(1, vol)
    den = [v + m2*(1-v) for v in u]
    p = [m2*(1-v)/d for v, d in zip(u, den)]
    zero = prod(den)*prod(1-q for q in p)
    ck("zero mark", zero == prod(u))
    for keep in [0, 1]:
        for threshold in [F(1, 4), F(3, 4), F(1)]:
            for i in range(3):
                weight = keep*(u[i] <= threshold)*(i+1)**2
                term = prod(den)*p[i]*prod(1-p[k] for k in range(3) if k != i)
                reduced = (1-u[i])*prod(u[k] for k in range(3) if k != i)
                ck("one mark", vol*term*weight == reduced*weight)
                if u.count(0) >= 2:
                    ck("unsaturated", term == reduced == 0)
                if u.count(0) == 1 and not u[i]:
                    ck("saturated", vol*term == prod(v for v in u if v))
print(dict(counts))
print("Total", sum(counts.values()))
