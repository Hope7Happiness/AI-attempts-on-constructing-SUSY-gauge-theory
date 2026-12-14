"""Exact diagnostics for overlap_complex_high_modes_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. Paired charge matrices
with complex high factors and direct sums of squared compound minors.
"""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def elementary(v):
    e = [1]
    for a in v:
        e = [x+a*y for x, y in zip(e+[0], [0]+e)]
    return e


# Frobenius square of a compound matrix, with Gaussian-integer entries
# encoded as pairs. A complex doubled matrix diag(B,B.T) has B's
# singular values once per charge pair, including at a zero.
def minors(B):
    def mul(a, b):
        x, y = a
        s, t = b
        return x*s-y*t, x*t+y*s

    def term(rows, cols):
        u = (1, 0)
        for i, j in zip(rows, cols):
            u = mul(u, B[i][j])
        return u

    def squared(rows, cols):
        x = y = 0
        for p in permutations(cols):
            sign = (-1)**sum(i > j for i, j in combinations(p, 2))
            s, t = term(rows, p)
            x += sign*s
            y += sign*t
        return x*x+y*y

    n = len(B)
    for k in range(n+1):
        sub = list(combinations(range(n), k))
        yield sum(squared(r, c) for r, c in product(sub, repeat=2))


for k in range(14):
    U = (k%4-1, (k+1)%5-2)
    A = tuple(tuple(U[i] if i == j else 0 for j in range(2)) for i in range(2))
    J = tuple(tuple((k*(i+1)+3*i+j+1)%5-2 for j in range(2)) for i in range(2))
    if k == 0:
        J = ((0, 0), (0, 0))
    for reverse in (False, True):
        def skew(M):
            return [[(M[i][j-2] if i < 2 else -M[j][i-2]) if (i < 2) != (j < 2)
                     else 0 for j in range(4)] for i in range(4)]

        E = skew(J)
        L = skew(A)
        if reverse:
            L = [[a+b for a, b in zip(x, y)] for x, y in zip(L, E)]
            E = [[-a for a in row] for row in E]
        for x, y in ((0, 0), (1, 0), (1, 2), (-1, 3), (0, -1), (0, 1)):
            B = [[(int(i == j)+L[i][j]+x*E[i][j], y*E[i][j])
                  for j in range(4)] for i in range(4)]
            C = list(minors(B))
            diag = [sum(a*a+b*b for a, b in row) for row in B]
            check(all(u <= v for u, v in zip(C, elementary(diag))))
            if reverse:
                # Direct reversal. 1-z has the opposite imaginary part.
                A0, J0 = skew(A), skew(J)
                B0 = [[(int(i == j)+A0[i][j]+(1-x)*J0[i][j], -y*J0[i][j])
                       for j in range(4)] for i in range(4)]
                check(B == B0)
            else:
                for delta in (Q(1, 3), Q(1), Q(3)):
                    w = [1+(1+delta)*sum(t*t for t in row) for row in L]
                    u = [(1+1/delta)*(x*x+y*y)*sum(t*t for t in row) for row in E]
                    check(all(t <= a+b for t, a, b in zip(diag, w, u)))
                    for m in range(5):
                        factor = 1
                        for v in u:
                            factor *= 1+Q(m, 4)*v
                        check(C[m] <= elementary(w)[m]*factor)

# Doubly stochastic averaging of a list and direct expansion (3).
for n in range(1, 14):
    for k in range(16):
        v = [(k*i+2*i*i+1)%11 for i in range(n)]
        z = [Q(v[i]+2*v[i-1]+4*v[(i+k)%n], 7) for i in range(n)]
        w = [1+t for t in v]
        e, f = elementary(v), elementary(z)
        a, b = elementary(w), elementary([x+y for x, y in zip(w, z)])
        for m in range(n+1):
            check(e[m] <= f[m])
            factor = 1
            for t in z:
                factor *= 1+Q(m, n)*t
            check(b[m] <= a[m]*factor)
            for j in range(m+1):
                for l in range(n-j+1):
                    check(comb(m-j, l)*n**l <= comb(n-j, l)*m**l)

# Exact finite tail in the circle bound, including the optimizing radius.
for j in range(1, 13):
    for s in (Q(1, 32), Q(3, 5), Q(8)):
        r = 1+j/(2*s)
        check(sum(r**(-k) for k in range(j, 21)) == (r**(1-j)-r**(-20))/(r-1))
        check(r**(1-j)/(r-1) <= (2*s/j)**j)

print(f"Overlap complex high modes: {checks} exact checks passed")
