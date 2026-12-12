"""Finite algebra and powers in the four-dimensional density proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import Matrix, diag, eye, zeros

counts = Counter()


def check(k, pred):
    assert pred, k
    counts[k] += 1


for n in (2, 3, 4):
    T = Matrix(n, n, lambda i, j: F(i+1, 4) if i == j else F(i+j+1, 100*n))
    Td = diag(*T.diagonal())
    To = T-Td
    v = Matrix([(-1)**i for i in range(n)])
    for sample in range(1, 6):
        H = diag(*(F(sample+i, 64) for i in range(n)))
        Jd = (eye(n)+H*Td).inv()*H
        J = (eye(n)+H*T).inv()*H
        X = -Jd*To
        check("inverse", J == (eye(n)-X).inv()*Jd)
        partial = zeros(n)
        for q in range(5):
            terms = []
            for p in product(range(n), repeat=q+1):
                num = prod(Jd[i, i] for i in p)*v[p[0]]*v[p[-1]]
                num *= prod(-To[i, j] for i, j in zip(p, p[1:]))
                terms.append(num)
            check("individual paths", sum(terms) == (v.T*X**q*Jd*v)[0])
            if q:
                check("sum over edges", sum(abs(r) for r in terms) <=
                      max(map(abs, Jd))**(q+1)*sum(map(abs, To))**q)
            partial += X**q*Jd
            check("remainder", J-partial == X**(q+1)*J)

for a in range(-4, 5):
    for b in range(-4, 5):
        for d in [F(1, 8), F(1, 4), F(1, 2)]:
            def phase(x, y):
                return x*y + a*x + b*y + (a-b)*x*x + b*y*y
            for x, y, sx, sy in product([-d, -2*d], [-d, -2*d], [d, 2*d], [d, 2*d]):
                diff = phase(x+sx, y+sy)-phase(x, y+sy)-phase(x+sx, y)+phase(x, y)
                check("mixed", diff == sx*sy)
                check("interval", d*d <= diff <= 4*d*d)

for j in range(1, 101):
    L = 2**(2*j)
    V = L**8
    h = F(1, 1+j)
    scale = F(2**j, V)*h**2
    check("off-diagonal l1", L*F(1, L**2) == F(1, L))
    check("low Fourier region", F(L**2, 2**(19*j)) <= F(1, L**2))
    check("high Fourier region", F(1, 2**(5*j)) <= F(1, L**2))
    check("Taylor degree", F(2**j, L)**20 <= F(1, L**10))
    check("graph scale", scale <= F(1, L**6))
    for k in range(1, 8):
        s = scale/k
        check("cofactor", (V*s/h**2)**4/L**2 == F(1, k**4))
        check("vacuum", s**2/scale**2 * (V*s/h**2)**4/L**2 == F(1, k**6))
        check("gain", (V*s/h**2)**6 == L**3*F(1, k**6))
print(dict(counts))
print("Total", sum(counts.values()))
