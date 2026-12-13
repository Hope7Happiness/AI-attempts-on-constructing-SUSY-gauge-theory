"""Exact local shift and exterior Fourier calculations."""
from itertools import product, combinations
from math import prod
from fractions import Fraction as F
from sympy import (I, Matrix, Rational as R, eye, zeros, kronecker_product,
                   Symbol, cancel)


passed = 0


def check(ok):
    global passed
    assert ok
    passed += 1


# A unitary covariant half-Laplacian with a canonical charge pair.
# In the complex continuation the SO(3) action still uses the transpose.
J = Matrix([[0, 1], [-1, 0]])
Y = Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
T = Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
for beta in [2, 5, 11]:
    h = R(1, beta)
    x = R(100*beta-1, 100*beta)
    c, s = (x+x**-1)/2, (x-x**-1)/(2*I)
    G = Matrix([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    check(G.T*G == eye(3) and G.det() == 1 and G.H != G.T)
    N = 3
    for mask, seam in product(range(1, 1 << N), (-1, 1)):
        shift = zeros(3*N)
        shifted = zeros(3*N)
        dot = zeros(3*N)
        ends = set()
        for i in range(N):
            j = (i+1) % N
            use = (mask >> i) & 1
            U = eye(3) if i != N-1 else seam*T
            rows, cols = slice(3*i, 3*i+3), slice(3*j, 3*j+3)
            shift[rows, cols] = U
            shifted[rows, cols] = G*U if use else U
            dot[rows, cols] = Y*U if use else zeros(3)
            if use:
                ends.update([i, j])
        E = [3*i+j for i in sorted(ends) for j in range(3)]
        P = eye(3*N)[:, E]
        check(P.cols <= 6*mask.bit_count())
        check(shifted.T*shifted == eye(3*N))
        D = (1+h)*eye(3*N)-(shift+shift.T)/2
        delta = (shift+shift.T-shifted-shifted.T)/2
        check(P*P.T*delta*P*P.T == delta)
        A = kronecker_product(D+delta, J)
        check(A.T == -A)
        inv = D.inv()
        X = inv*delta
        check((I*(inv*(dot+dot.T)).trace()).as_real_imag()[0] == 0)
        hs = (P.T*inv**2*P).trace()
        check(hs <= beta*(P.T*inv*P).trace())
        check((X.H*X).trace().expand() <= hs*(1-x)**2*4)
        check((X.H*X).trace().expand() < R(1, 4))
        check(abs(X.trace().as_real_imag()[0]) <= 4*beta*P.cols*(1-x)**2)
        check(cancel((D+delta).det()-D.det()*(eye(3*N)+X).det()) == 0)

# One site with a zero color sector after restoration. The skew matrix
# is congruent to the charged pair model, including the selected minors.
for n in range(2, 6):
    for t in (0, I*R(1, 13), -I*R(1, 13)):
        v = Matrix([1+t*i for i in range(n)])
        B = v*v.T
        D = B+eye(n)/5
        inv = D.inv()
        for k in range(n+1):
            for external in combinations(range(n), k):
                keep = [i for i in range(n) if i not in external]
                result = sum((-R(1, 5))**l *
                             inv.extract(external+subset, external+subset).det()
                             for l in range(n-k+1)
                             for subset in combinations(keep, l))
                check(cancel(result*D.det()-B.extract(keep, keep).det()) == 0)
                if k < n-1:
                    check(cancel(result) == 0)

# Finite harmonic sums and the cost of adjoining independent words.
x = Symbol('x')
r = 1/(1-x)
for power in range(3):
    r = cancel((x*r).diff(x))
check(cancel(r-(1+4*x+x**2)/(1-x)**4) == 0)
for d in range(2, 41):
    y = F(1, d)
    s = (1+4*y+y*y)/(1-y)**4
    check(s-1 <= 102*y)
    for a in range(1, 6):
        exact = sum(prod((l+1)**3*y**l for l in labels)
                    for labels in product(range(4), repeat=a) if any(labels))
        check(exact <= s**a-1 <= (1+102*y)**a-1)
        check(exact == (1+8*y+27*y*y+64*y**3)**a-1)
print(f"{passed} finite assertions passed")
