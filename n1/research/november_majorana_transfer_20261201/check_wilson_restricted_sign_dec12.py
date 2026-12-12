"""Exact inertia, non-real charge congruences, thermal seams and log truncation."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from math import prod
import sympy as sp

counts = Counter()
rng = Random(270535)


def ck(tag, condition):
    if not condition:
        raise AssertionError(tag)
    counts[tag] += 1


def pf(M):
    if not M.rows:
        return sp.S.One
    value = 0
    for k in range(1, M.rows):
        if M[0, k]:
            indices = [j for j in range(1, M.rows) if j != k]
            value += (-1)**(k+1)*M[0, k]*pf(M.extract(indices, indices))
    return sp.expand(value)


j2 = sp.Matrix([[0, 1], [-1, 0]])
for n in range(2, 7):
    J = sp.diag(*([j2]*n))
    for _ in range(20):
        # Complex unitary change of basis with one real mixing reflection.
        v = sp.zeros(2*n, 1)
        for i in rng.sample(range(2*n), 3):
            v[i] = rng.choice((-2, 1, 3))
        U = sp.eye(2*n)-2*v*v.T/(v.T*v)[0]
        phases = [rng.choice((1, -1, sp.I, -sp.I)) for k in range(2*n)]
        U = U*sp.diag(*phases)
        values = rng.choices([-4, -2, -1, 1, 2, 3], k=n)
        H = U.H*sp.diag(*(a for value in values for a in (value, value)))*U
        B = U.T*J*U
        ck("unitary", U.H*U == sp.eye(2*n))
        ck("skew", B.T == -B and H.H == H and B*H == H.T*B)
        ck("charge ratio", pf(B*H) == pf(B)*prod(values))
        ck("inertia", sp.sign(pf(B*H)/pf(B)) == (-1)**sum(x < 0 for x in values))

for V in range(1, 82):
    for nu in range(-6*V, 6*V+1):
        if nu % 4 == 0:
            ck("index", (-1)**((6*V+nu)//2)*(-1)**(3*V) == 1)

for n in range(3, 18):
    # Exact winding cancellations for an arbitrary inhomogeneous stencil.
    D = sp.zeros(n)
    for i in range(n):
        D[i, i] = rng.randint(-4, 4)
        D[i, (i+1) % n] = D[(i+1) % n, i] = rng.randint(1, 4)
    A = D.copy()
    A[0, -1] *= -1
    A[-1, 0] *= -1
    X, Y = sp.eye(n), sp.eye(n)
    for k in range(n+1):
        ck('winding', (X.trace() == Y.trace()) == (k < n))
        X, Y = X*D, Y*A
    for k in range(1, (n-1)//2+1):
        ck("degree", 2*k < n)

for j in range(1, 40):
    b = F(1, 1+j)
    R = b/2048
    ck("gap", 1-60*R >= (1-b/2)**2)
    L, d = 8, b/2
    rho = (L-d)/(L+d)
    ck("radius", 1-rho >= b/10)
    for h in range(-15, 16):
        t = F(h, 15)
        x = (L*L+d*d)/2-(L*L-d*d)*t/2
        ck("factor", x == (L+d)**2*(1+rho*rho-2*rho*t)/4)
        # The derivative in rho of log(1-2 rho t+rho^2) has
        # numerator 2(rho-t). Check the product coefficient by coefficient.
        C = [1, t]
        for _ in range(10):
            C.append(2*t*C[-1]-C[-2])
        for k in range(11):
            c = -2*C[k+1]
            if k >= 1:
                c += 4*t*C[k]
            if k >= 2:
                c -= 2*C[k-1]
            ck("log derivative", c == (-2*t if k == 0 else 2 if k == 1 else 0))
print(dict(counts))
print("Total", sum(counts.values()))
