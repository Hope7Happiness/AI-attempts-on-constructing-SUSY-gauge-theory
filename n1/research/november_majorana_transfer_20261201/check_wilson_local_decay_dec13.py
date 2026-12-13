"""Exact diagnostics for Wilson decay under a single coordinate tilt."""
from fractions import Fraction as F
from itertools import product
import sympy as sp

count = 0


def check(value):
    global count
    assert value
    count += 1


# H_m^2 split by the first-axis motion on the common short chart.
# A noncommuting pair of signed shifts. End slices are excluded only
# after the operations on the full cyclic lattice.
N = 5
pauli1 = sp.Matrix([[0, 1], [1, 0]])
pauli3 = sp.diag(1, -1)
site = sp.eye(2*N)
I = sp.eye(4*N)
g1, g2 = [sp.kronecker_product(site, x) for x in (pauli1, pauli3)]
keep = list(range(4, 4*N-4))
for seam, other in product((-1, 1), repeat=2):
    U, V = sp.zeros(2*N), sp.zeros(2*N)
    for x, y in product(range(N), range(2)):
        U[2*x+y, 2*((x+1) % N)+y] = (seam if x == N-1 else 1)*(-1)**(x*y)
        V[2*x+y, 2*x+(1-y)] = (other if y else 1)*(-1)**(x+y)
    U, V = (sp.kronecker_product(w, sp.eye(2)) for w in (U, V))
    check(U.T*U == I and V.T*V == I and U*V != V*U)
    L, K = I-(U+U.T)/2, I-(V+V.T)/2
    X, Y = L+g1*(U-U.T)/2, K+g2*(V-V.T)/2
    mix = X.T*Y+Y.T*X
    for m in (sp.Rational(1, 2592), -sp.Rational(1, 2592), -sp.Rational(1, 5)):
        D = m*I+X+Y
        sq = D.T*D
        check(sq == m**2*I+2*(1+m)*(L+K)+mix)
        move = -2*(1+m)*(I-L)+mix-2*K
        for i in range(4*N):
            for j in range(4*N):
                check(move[i, j] == (sq[i, j] if i//4 != j//4 else 0))
        if m < 0:
            X0 = X+Y
            check(sq == -m*(X0-I).T*(X0-I)+(1+m)*X0.T*X0+m*(1+m)*I)
        for p in (sp.Rational(3, 2), 1+m, 1/(1+m)):
            E = sp.diag(*(p**(i//4) for i in keep))
            cut = sq.extract(keep, keep)
            tilted = E*cut*E.inv()
            check((tilted+tilted.T)/2 == cut+((p+1/p)/2-1)*move.extract(keep, keep))

# Compression of the square versus square of the compression.
for n in range(5, 9):
    one = sp.eye(n)
    H = sp.diag(*(i % 4-1 for i in range(n)))
    for i in range(n):
        H[i, (i+1) % n] = sp.I
        H[(i+1) % n, i] = -sp.I
    q = sp.diag(*(sp.Rational(i+1, n) for i in range(n)))
    for t in (0, sp.Rational(1, 3), 8):
        W = H+sp.I*(q+t*one)
        for j in range(1, n-1):
            f = one[:, j]
            v = W.H.inv()*f
            for k in range(j+1, n):
                P = sp.diag(*[int(1 <= i < k) for i in range(n)])
                check(P*H**2*P != (P*H*P)**2)
                z = P*(H**2+t*t*one)*P*v
                y = P*(H+sp.I*t*one)*(f+sp.I*q*v)-P*H**2*(one-P)*v
                check((z-y).expand() == sp.zeros(n, 1))

# Rational cosh values and the terms retained in (6).
for sign, j in product((-1, 1), range(1, 301)):
    u = F(1, 2592*j)
    m = sign*u
    d = 1+m
    big = (d+1/d)/2-1
    check(2*d*big == m*m and 0 < big < u*u)
    for sigma in (F(1, 21), F(1, 1000), F(1, 10**6)):
        eps = sigma*u/256
        delta = (1-sigma)**2*big
        check((1-sigma/2)*u-2*delta > 0)
        check((1-sigma/2)*(u*u-60*u*eps)-(2*d+15*eps)*delta >= sigma*u*u/2)
        A = max(10**8, 1000/sigma)
        check(A*sigma >= 1000)
        check(A*(F(1, 40000)-F(1, 50000)) > 4)
check(F(9*512, 10000) < F(1, 2))
check(F(32*16*512, 10000) > 20)
print(count, "exact assertions")
