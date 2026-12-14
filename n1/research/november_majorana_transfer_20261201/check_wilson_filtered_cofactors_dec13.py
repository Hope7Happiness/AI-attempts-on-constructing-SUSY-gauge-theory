"""Finite algebra checks for wilson_filtered_cofactors_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. Rational toy paired
matrices include singular strata and noncommuting derivatives.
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


# Clear (1+y)^(2K+1) in f at high frequency y = (v/z)^(2 ell).
def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


for K in range(14):
    for j in range(K+2):
        coeff = choose(2*K, j-1)+sum(
            Q(comb(2*i, i), 2)*(choose(2*K-2*i, j-i-1)-choose(2*K-2*i, j-i))
            for i in range(1, K+1))
        check(coeff == (0 if j <= K else Q(comb(2*K+2, K+1), 2)))


def add(A, B, k=1):
    return tuple(x+k*y for x, y in zip(A, B))


def mul(A, *rest):
    for B in rest:
        a, b, c, d = A
        e, f, g, h = B
        A = (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
    return A


def det(A):
    a, b, c, d = A
    return a*d-b*c


def adj(A):
    a, b, c, d = A
    return d, -b, -c, a


I = (1, 0, 0, 1)
O = (0, 0, 0, 0)
J = (1, -1, -1, 0)


def datum(H, v):
    # ell=1, K=0. The cofactor is P H^(-1) times the filter
    # on two double eigenvalues. Its numerator is cubic.
    D = add(mul(H, H), I, v*v)
    return mul(adj(H), adj(D)), det(D)


def deriv(f):
    return (-f(2)+8*f(1)-8*f(-1)+f(-2))*Q(1, 12)


singular = different = 0
for a, b, c, v in product(range(-2, 3), range(-2, 3), range(-2, 3), (1, 2, 4)):
    H = (a, b, b, c)
    # Pf(-C H) with C the direct sum of two unit pairs, H acting
    # by a real symmetric matrix tensored with the two-slot identity.
    check(det(H) == (-a)*(-c)+(-b)*b)
    check(mul(H, adj(H)) == add(O, I, det(H)))
    singular += int(det(H) == 0)
    different += int(mul(H, J) != mul(J, H))
    n, d = datum(H, v)
    check(d > 0)
    M = add(mul(H, H), I, v*v)
    R = add(O, adj(M), Q(1, d))
    Mp = add(mul(H, J), mul(J, H))
    left = add(mul(adj(J), R), mul(adj(H), R, Mp, R), -1)
    dp = deriv(lambda t: datum(add(H, J, t), v)[1])
    for i in range(4):
        np = deriv(lambda t: datum(add(H, J, t), v)[0][i])
        check(left[i] == (np*d-n[i]*dp)/d**2)
    check(add(O, n, Q(1, d)) == mul(R, adj(H)))
check(singular > 0 and different > 0)

for k in range(8):
    for j in range(k+1):
        for m in range(1, 13):
            g = Q(1, m+1)
            d = g*g/2
            v = d/(8+m)
            check(g**(-2*(k-j))*d**(-j) == Q(1, 2**(k-j))*d**(-k))
            check(d**(-(k-j))*v**(-j) <= d**(-k)*(d/v)**k)
            check(4*v/d <= Q(1, 2))

print(f"Wilson filtered cofactors: {checks} exact checks passed")
