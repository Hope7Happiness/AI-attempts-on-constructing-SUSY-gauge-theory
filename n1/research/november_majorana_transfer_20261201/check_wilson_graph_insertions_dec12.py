"""Shared scalar and open matrix gluing on a crossing bond."""
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import Matrix, eye, I, diag, trace

passed = 0


def check(ok):
    global passed
    assert ok
    passed += 1


B = [eye(2), diag(I, -I), Matrix([[0, 1], [-1, 0]]), Matrix([[0, I], [I, 0]])]


def coord(U):
    return [trace(A.H*U).expand()/2 for A in B]


rotations = [B[1], B[3], (3*B[0]+4*B[2])/5, (5*B[1]-12*B[3])/13,
             sum(B, Matrix.zeros(2))/2]
for g, h in product(rotations, repeat=2):
    w = (g*h.H).expand()
    check((w*w.H).expand() == eye(2) and w.det().expand() == 1)
    # Linear forms in g at fixed h become linear in w with no loss.
    A = Matrix.hstack(*(Matrix(coord(t*h)) for t in B))
    check(A.T*A == eye(4))
    check(Matrix(coord(g)) == A*Matrix(coord(w)))
    c, d = coord(g), coord(h)
    c0 = Matrix(coord(w))
    M = Matrix(4, 4, lambda i, j: coord(B[i]*B[j].H)[2])
    check((Matrix(c).T*M*Matrix(d))[0] == c0[2])
    for sign in (-1, 1):
        G, H = (g, h) if sign > 0 else (h, g)
        joined = w if sign > 0 else w.H
        for labels in [(), (0,), (2, 2), (0, 1, 2), (3, 2, 0, 2)]:
            f = prod(c[i] for i in labels)
            f1 = prod((A*Matrix(coord(w)))[i] for i in labels)
            Fh = prod(d[3-i] for i in labels)
            check(f == f1 and abs(Fh) <= 1)
            for i, j in product(range(2), repeat=2):
                lhs = sum(f*G[i, k]*(Fh*H[j, k]).conjugate() for k in range(2))
                check(lhs.expand() == (f1*Fh*joined[i, j]).expand())
            check(trace(f*G*(Fh*H).H).expand() == (f1*Fh*trace(joined)).expand())

# Every retained center has the old multiplicity at most, even on odd periods.
for N in range(9, 52):
    d = 2*N
    original = [1+((i*i+3*i+2) % 7) for i in range(N)]
    for r in range(1, 4):
        survivors = 0
        for plane in range(1, d, 2):
            for side in range(2):
                out = [0]*N
                for j, m in enumerate(original):
                    level = (2*j-plane-side*N) % d
                    if 2*r < level < N-2*r:
                        out[j] += m
                        out[(plane-j) % N] += m
                        survivors += 2*m
                check(max(out) <= max(original))
                check(all(t == 0 or t in original for t in out))
        mean = F(survivors, d)
        check(mean <= sum(original))
        check(mean >= (1-F(4*r+2, N))*sum(original))

# The squared product estimate uses t=beta times the full cube deficit.
# Multiply by an explicit Taylor lower bound for exp(t/(2*M)).
for m in range(1, 13):
    for j in range(100):
        t = F(j*j, 19)
        x = t/(2*m)
        check((1+t)**2 <= 8*m*m*(1+x+x*x/2))
for n in range(1, 60):
    for N in (10*n, 30*n+2, 64*n-1):
        D = 64*n
        period = N*32
        steps = 8*((period+D-1)//D)
        check(period >= D and steps*n <= period//4)
        check(F(3, 4)*F(1, 2) > F(1, 4))
print(f"{passed} finite assertions passed")
