"""Exact checks of wilson_quadratic_response_dec13.md, issue 270.

OpenAI Codex GPT-6 /root, under Li Botao. Auxiliary finite matrices
only. The gauge integral estimates are analytical.
"""

from fractions import Fraction as Q
from itertools import product, permutations

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def matrix(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


def tr(A):
    return list(zip(*A))


def mul(A, *rest):
    for B in rest:
        bt = tr(B)
        A = [[sum(x*y for x, y in zip(r, c)) for c in bt] for r in A]
    return A


def trace(A):
    return sum(row[i] for i, row in enumerate(A))


def add(A, B, s=1):
    return [[x+s*y for x, y in zip(r, u)] for r, u in zip(A, B)]


def hs2(A):
    return sum(x*x for r in A for x in r)


def sub(A, ids):
    return [[A[i][j] for j in ids] for i in ids]


def pf(A):
    if not A:
        return 1
    return sum((-1)**(j+1)*x*pf(sub(A, [i for i in range(1, len(A)) if i != j]))
               for j, x in enumerate(A[0]) if j and x)


J = [[0, 1], [-1, 0]]
for m, a, seed in product(range(1, 7), (-3, -1, 1, 2), range(6)):
    A = matrix(2, lambda i, j: a*J[i][j])
    inv = matrix(2, lambda i, j: Q(-J[i][j], a))
    D = matrix(m, lambda i, j: i-j+seed*(i*i-j*j))
    B = [[(i*j+2*i+seed*j+seed)%7-3 for j in range(m)] for i in range(2)]
    H = [x+y for x, y in zip(A, B)]+[[-v for v in x]+y for x, y in zip(tr(B), D)]
    S = add(D, mul(tr(B), inv, B))
    for mask in range(1 << m):
        ids = [i for i in range(m) if mask & (1 << i)]
        check(pf(sub(H, [0, 1]+[i+2 for i in ids])) == a*pf(sub(S, ids)))

# In four internal slots the linear and quadratic coefficients of
# Pf(J-zH) can be extracted from evaluations at z=1,-1.
A = matrix(4, lambda i, j: J[i%2][j%2] if i//2 == j//2 else 0)
for entries in product((-1, 0, 1), repeat=6):
    it = iter(entries)
    U = matrix(4, lambda i, j: next(it) if i < j else 0)
    H = add(U, tr(U), -1)
    hi, lo = pf(add(A, H, -1)), pf(add(A, H))
    c = Q(hi-lo, 2)
    d = Q(hi+lo, 2)-1
    X = mul(A, H)
    check(2*c == trace(X))
    check(4*d-2*c*c == -trace(mul(X, X)))
    # Each pair factor is multiplied on the left by a nonsymmetric
    # change of columns, preserving the cyclic quadratic trace identity.
    V = matrix(4, lambda i, j: (i*j+H[i][j]+2*i-j)%5-2)
    P = mul(A, tr(V), H, V)
    R = mul(H, V, A, tr(V))
    check(trace(mul(P, P)) == trace(mul(R, R)))

grp = []
for p in permutations(range(3)):
    k = sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
    for a, b in product((-1, 1), repeat=2):
        s = [a, b, a*b*(-1)**k]
        grp.append(matrix(3, lambda i, j: s[i]*int(j == p[i])))
for x, y in product(grp, repeat=2):
    both = add(x, tr(y))
    check(trace(mul(both, tr(both))) == 12-hs2(add(x, tr(y), -1)))
    check(hs2(add(x, tr(y), -1)) == 6-2*trace(mul(x, y)))

for n in range(1, 52):
    beta = n**4
    check(sum(Q(r, beta) for r in range(1, n+1)) <= Q(1, n*n))
    check(sum(Q(1, r**3) for r in range(n+1, 4*n)) <= Q(1, 2*n*n))
    b = Q(1, beta)
    check(b*n*n == Q(1, n*n))
    check(Q(1, n*n)*n == Q(1, n))

print(f"Wilson quadratic response: {checks} exact checks passed")
