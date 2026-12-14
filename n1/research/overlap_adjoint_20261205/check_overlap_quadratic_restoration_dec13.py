"""Exact checks for overlap_quadratic_restoration_dec13.md.

OpenAI Codex GPT-6 /root under Li Botao. Tests on real off-diagonal
chirality blocks with their charge copies and on positive mass lists.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


# Skew block [[0,A],[-A.T,0]], each slot a charge pair. The fourth
# root reduces to det(I+x^2 A.T A) for a real 2 by 2 block A.
def scalar(a, x2):
    return 1+x2*sum(t*t for t in a)+x2*x2*(a[0]*a[3]-a[2]*a[1])**2


for i in range(65):
    A = tuple((i*(j+1)+j*j+2)%7-3 for j in range(4))
    J = tuple((i*(j+3)+2*j+1)%5-2 for j in range(4))
    if i == 0:
        J = (0, 0, 0, 0)
    if i == 1:
        J = tuple(-v for v in A)
    C = tuple(a+b for a, b in zip(A, J))
    for d, x, r in product((Q(7, 6), Q(2), Q(4)), (Q(0), Q(2, 3), Q(8)), (0, 2, 4)):
        delta = d*d-1
        p = x**r*scalar(C, x*x)
        lo = (x/d)**r*scalar(A, (x/d)**2)
        hi = (x*d)**r*scalar(A, (x*d)**2)
        check(d**r*lo <= p*scalar(J, x*x/delta))
        check(p*d**r <= hi*scalar(J, x*x*(1+1/delta)))
        check(d**r*lo == x**r*scalar(A, x*x/(1+delta)))
        check(hi/d**r == x**r*scalar(A, x*x*(1+delta)))
        if x == 0:
            check(p == lo == hi == int(r == 0))

# Contact errors for every degree, including empty and forced lists.
for R in (2, 4, 6, 8, 10, 12):
    for shift in range(R//2+2):
        u = [0 if i < shift else (3*i+shift+1)%7+1 for i in range(R//2+1)]
        top = sum(u)
        for a in range(R+1):
            D = [Q(comb(a, j), comb(R, j)) for j in range(R+1)]
            g = sum(D[2*j]*v for j, v in enumerate(u))
            f = sum(D[j+k]*v*w for j, v in enumerate(u) for k, w in enumerate(u))
            e = f-2*u[0]*g+u[0]**2
            check(u[0] <= g <= top and g*g <= f <= top**2)
            check(0 <= e <= top**2-u[0]**2)
            if a == R:
                check(e == (top-u[0])**2 and f == top**2)

# Nonnegative measures on two fields. The last expression is the
# cleared Cauchy-Schwarz deficit after squaring the cross terms.
for p, q, u, v, a, b in product(range(5), repeat=6):
    if u > p or v > q:
        continue
    diff = (a*p+b*q)**2-(a*u+b*v)**2-a*a*(p*p-u*u)-b*b*(q*q-v*v)
    check(diff >= 0)
    check(diff**2-4*a*a*b*b*(p*p-u*u)*(q*q-v*v) == 4*a*a*b*b*(p*v-q*u)**2)

print(f"Overlap quadratic restoration: {checks} exact checks passed")
