"""Exact shifted Wilson mixed moments. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


def mul(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def adj(A):
    return list(zip(*A))


def add(A, B, f=1):
    return [[u+f*v for u, v in zip(x, y)] for x, y in zip(A, B)]


def inner(A, B):
    return sum(x*y for a, b in zip(A, B) for x, y in zip(a, b))


def diag(v):
    return [[x*int(i == j) for j in range(len(v))] for i, x in enumerate(v)]


def prod(*A):
    t = A[0]
    for x in A[1:]:
        t = mul(t, x)
    return t


# P_n in powers of xy with (x-y)^2 as the other homogeneous variable.
ps = [[2], [1, 2]]
for n in range(2, 8):
    p1, p2 = ps[-1], ps[-2]
    ps.append([x+2*y-z for x, y, z in zip(p1+[0], [0]+p1, [0, 0]+p2)])
for n in range(1, len(ps)):
    check(ps[n][n] == 2)
    for x, y in product(range(-3, 4), repeat=2):
        check(sum(t*(x*y)**i*(x-y)**(2*(n-i)) for i, t in enumerate(ps[n]))
              == x**(2*n)+y**(2*n))

for seed in range(1, 9):
    v = [1+seed, 3, 4, seed+7]
    w = [2, 1+seed, 5]
    h, g = diag(v), diag(w)
    invh, invg = diag([F(1, x) for x in v]), diag([F(1, x) for x in w])
    T = mul(h, h)
    d = [[(i-j)*(seed+i+j) for j in range(4)] for i in range(4)]
    X = [[(i+seed*j+1) % 5-2 for j in range(3)] for i in range(4)]
    xi = mul(invh, X)
    Xm, Xp = prod(invh, X, g), prod(h, X, invg)
    check(inner(Xm, Xp) == inner(X, X))
    check(mul(T, xi) == mul(Xp, g))
    check(mul(Xm, invg) == xi)
    check(mul(T, d) != mul(d, T))
    ds, ads = [diag([1]*4)], [T]
    for _ in range(14):
        ds.append(mul(ds[-1], d))
        ads.append(add(mul(d, ads[-1]), mul(ads[-1], d), -1))
    for n in range(1, len(ps)):
        A = prod(ds[2*n], T, xi)
        D = prod(T, ds[2*n], xi)
        pure = F((-1)**n, 2)*inner(xi, add(A, D))
        check(pure == inner(mul(ds[n], Xm), mul(ds[n], Xp)))
        target = inner(mul(ds[n], xi), prod(T, ds[n], xi))
        cost = 0
        for i in range(n):
            word = prod(ds[i], ads[2*(n-i)], ds[i], xi)
            term = F(-ps[n][i]*(-1)**n, 2)*inner(xi, word)
            cost += term
        check(target == pure+cost)
        if n == 1:
            check(2*cost == inner(xi, mul(ads[2], xi)))
    for J in ([1]*4, [2, 3, 1, 5]):
        check(inner(Xm, mul(diag(J), Xp)) == inner(X, mul(diag(J), X)))

# Positive scalar symbols at rational points, H^2=X(X+4).
for i in range(2, 21):
    t = F(i+1, i)
    x, H = t+1/t-2, t-1/t
    check(H**2 == x*(x+4))
    for q in (F(-2), F(1, 3), F(3), H/x):
        check(H-2*q*x+q*q*x*x/H == (H-q*x)**2/H)
        check((H-q*x)**2/H >= 0)
    check(F(1, 2)*F(1, 2) == F(1, 4))
    check(-F(1, 2)*H/8 == -H/16)
    check(2/H*(-H/8) == -F(1, 4))

print("Wilson charged slice:", checks, "exact checks")
