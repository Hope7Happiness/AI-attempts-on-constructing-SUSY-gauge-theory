"""Exact Wilson spectator spectra. Li Botao and OpenAI Codex GPT-6 /root."""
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


# Transfer and spectator spectra can be different. U is an exact
# rotation from the kinetic to the potential basis on the left.
U = [[F(3, 5), F(-4, 5), 0], [F(4, 5), F(3, 5), 0], [0, 0, 1]]
check(prod(U, adj(U)) == diag([1]*3))

for seed in range(1, 21):
    a, b = [seed+1, 3, 5], [2, 4, 6+seed, 7]
    R = [[(i+seed*j+2*i*j) % 11-5 for j in range(3)] for i in range(3)]
    Y = [[(3*j-i+seed+i*j) % 7-2 for j in range(3)] for i in range(3)]
    X = [[(2*i+j+seed+3*i*j) % 9-4 for j in range(4)] for i in range(3)]
    T = diag([x*x for x in a])
    inv = diag([F(1, x) for x in a])
    A = add(mul(R, T), mul(T, Y), -1)
    E = prod(adj(U), inv, A, inv, U)
    check(prod(diag(a), U, E, adj(U), diag(a)) == A)
    H = prod(diag(a), X, diag([F(1, x) for x in b]))
    J = prod(diag(a), H, diag([F(1, x) for x in b]))
    C = prod(adj(U), H)
    RHS = [prod(U, B, C) for B in (E, adj(E))]
    rj, yx = mul(R, J), mul(Y, X)
    rx, yj = mul(adj(R), X), mul(adj(Y), J)
    for i, j in product(range(3), range(4)):
        root = F(a[i], b[j])
        s = root**2
        v = rj[i][j]-s*yx[i][j]
        w = s*rx[i][j]-yj[i][j]
        check(v == root*RHS[0][i][j])
        check(w == root*RHS[1][i][j])
        for m in [F(1, 3), F(1), F(3, 2)]:
            r = m/s
            t = r/(1+r)
            check(t == m/(s+m))
            check(1-t == (1/r)/(1+1/r))
            check(v/(s+m) == t*rj[i][j]/m-(1-t)*yx[i][j])
            check(w/(s+m) == (1-t)*rx[i][j]-t*yj[i][j]/m)
            check(4*m*(root/(s+m))**2 <= 1)
    for m in [F(1, 3), F(1), F(3, 2)]:
        D = add(J, X, -m)
        for B in (R, Y):
            Z = add(prod(B, adj(B), D), prod(adj(B), B, D))
            left, right = mul(B, D), mul(adj(B), D)
            cost = inner(left, left)+inner(right, right)
            check(inner(D, Z) == cost)
            check(cost**2 <= inner(D, D)*inner(Z, Z))

# Exact incoming eigenvalue ratio. With zero error the two actions
# multiply by reciprocal factors at each step.
for i, j, k in product(range(1, 6), repeat=3):
    m = F(k, j)
    r = m*F(j, i)
    for n in range(6):
        check(F(k, i)**n == r**n)
        check(F(i, k)**n == r**(-n))
        t = r/(1+r)
        check(t*r**n == (1-t)*r**(n+1))
        check((1-t)*r**(-n) == t*r**(-n-1))
print("Wilson charged spectrum:", checks, "exact checks")
