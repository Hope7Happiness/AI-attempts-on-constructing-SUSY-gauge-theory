"""Exact comparisons with stacked free copies, kernels and dyadic scales."""
from fractions import Fraction as F
from itertools import product


checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# Interacting row u, diagonalized A (including nulls), free row i.
# Arbitrary rational contraction assembled via a normalized stack.
G = (F(-4), F(2), F(4, 3), F(-1), F(-2), F(4))
K = [[F(-1, 5), F(6, 7)], [F(4, 3), F(-3, 11)]]
for r, s in product(range(4), repeat=2):
    c = [F(r, 4), F(s, 4)]
    w = [F(2, 3), F(1, 3), F(-2, 3)]
    mat = [[c[x]*w[i//2]*(int(x == i % 2)) for i in range(6)] for x in range(2)]
    for x, z in product(range(2), repeat=2):
        check(sum(a*b for a, b in zip(mat[x], mat[z])) ==
              (c[x]**2 if x == z else 0))
    for x in range(2):
        for j in range(-8, 9):
            lam = F(j, 8)
            L = [lam*K[x][z]-int(x == z) for z in range(2)]
            check(1-lam*K[x][x] == -L[x])
            for i in range(6):
                kf = sum(K[x][z]*mat[z][i] for z in range(2))
                lf = sum(L[z]*mat[z][i] for z in range(2))
                check((1-lam*G[i])*mat[x][i] ==
                      lam*(kf-mat[x][i]*G[i])-lf)
                t, delta = F(1, 2), F(1, 4)
                if abs(lam) <= t and abs(1/G[i]) > t*(1+delta):
                    check(abs(1-lam*G[i]) >= delta/(1+delta))
                if abs(lam) > t and abs(1/G[i]) <= t*(1-delta):
                    check(abs(lam-1/G[i]) >= delta*t)

# Short op and long Hilbert--Schmidt ranges. Test R above and below 1.
for n in range(1, 41):
    u = F(1, 2**n)
    for j in range(n+1):
        t = F(1, 2**j)
        R = u/t**2
        check(R*t**3 == t*u)
        val = sum(min(F(1, 4**i), u**2) for i in range(60)
                  if 2**i >= max(1, R/2))
        check(val <= (4+2*(n-j))*u**2)
        check(sum(2**i for i in range(60) if 2**i < R) <= 2*R)
        for h in range(n, 43, 2):
            q = F(1, 2**h)
            lost = F(1, 2**((h-n)//2))
            split = lost/t
            check(t*split == (q/u)/(t*split))
            check(q/t <= lost and lost**2 == q/u)
# Squared variation of an orthogonal transport average.
for n in range(1, 35):
    for j in range(n+1):
        p = F(j, n)
        # SO(3) identity and pi rotation about first coordinate.
        mean = 2*p-1
        check(3-(1+2*mean**2) == 2*(p*(1-mean)**2+(1-p)*(1+mean)**2))
        check(3-(1+2*mean**2) <= 8*(1-p))
print("Overlap localized columns:", checks, "exact checks")
