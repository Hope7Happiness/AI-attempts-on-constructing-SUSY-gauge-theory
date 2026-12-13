"""Complete overlap line parity. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from math import comb
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def det(A):
    if not A:
        return F(1)
    if len(A) == 1:
        return A[0][0]
    A = [list(row) for row in A]
    v = F(1)
    for i in range(len(A)):
        j = next((j for j in range(i, len(A)) if A[j][i]), None)
        if j is None:
            return F(0)
        if j != i:
            A[i], A[j] = A[j], A[i]
            v *= -1
        x = A[i][i]
        v *= x
        for j in range(i+1, len(A)):
            c = A[j][i]/x
            A[j] = [a-c*b for a, b in zip(A[j], A[i])]
    return v


# Each selected line is one quaternionic coordinate. Real orthogonal
# changes on lines act also on their charge partners.
for R in [2, 4, 6, 8]:
    for seed in [1, 2]:
        v = [seed+i for i in range(R)]
        U = [[int(i == j)-F(2*v[i]*v[j], sum(x*x for x in v))
              for j in range(R)] for i in range(R)]
        for i, j in product(range(R), repeat=2):
            check(sum(a*b for a, b in zip(U[i], U[j])) == int(i == j))
        # Upper chirality is occupied on the unmoved identity of each pair.
        # Lower chirality is occupied on the moved zero of each pair.
        outcomes = {}
        for n in [0, 1]:
            for bits in product([0, 1], repeat=R//2):
                K = [[sum(U[2*l+(x ^ n)][i]*U[2*l+(x ^ n)][j]
                          for l, x in enumerate(bits))
                      for j in range(R//2)] for i in range(R//2)]
                outcomes[n, bits] = [det([row[:h] for row in K[:h]])
                                     for h in range(1+R//2)]
        for h, j in product(range(1+R//2), repeat=2):
            d = [F(0), F(0)]
            for bits in product([0, 1], repeat=R):
                d[sum(bits) % 2] += (outcomes[0, bits[:R//2]][h]
                                     * outcomes[1, bits[R//2:]][j])
            if h+j < R:
                check(d[0] == d[1])
        for h in range(R):
            check(sum((-1)**j*comb(R, j)*j**h for j in range(R+1)) == 0)
        check(sum((-1)**j*comb(R, j)*comb(j, R) for j in range(R+1)) == 1)

# Every possible residue and both cycle lengths of the actual period.
for b in [3, 9, 27, 81]:
    for y in range(b):
        shifts = {((y+b*z+b+1) % (32*b)//b-z) % 32 for z in range(32)}
        check(len(shifts) == 1)
        q = next(iter(shifts))
        check(q == 1+int(y == b-1))
        cycle = {q*i % 32 for i in range(32)}
        check(len(cycle) in [16, 32])
        for m in range(7):
            check((m*len(cycle)) % 2 == 0)
for n, q in [(4, 1), (4, 2), (8, 2)]:
    for m in product(range(3), repeat=n):
        counts = [2-m[i]+m[(i-q) % n] for i in range(n)]
        check(sum(counts) == 2*n)
        if sum(m) % 2:
            check(max(counts) > 2)

for b in [3, 9, 27]:
    for R in [2, 4, 6, 8]:
        x = F(2, b+1)
        R0 = x**R/F(b**(4*R+4))
        w = R0/(1+R0)
        M = 2*R+3
        Z0 = w/2**M
        for t in [F(0), F(1, 5), F(1, 2), F(1)]:
            bulk = ((1+x*x*t*t)/2)**M
            total = bulk*(w+(1-w)*(x*t)**R)
            check(total/Z0 == (1+x*x*t*t)**M*(1+b**(4*R+4)*t**R))
        Q = [[F(int(i == j), b**2) for j in range(2*R)] for i in range(2*R)]
        observed = det(Q)
        check(observed == F(1, b**(4*R)))
        check((1-w)*x**R*observed/2**M/Z0/2**(R-1) == F(b**4, 2**(R-1)))
        Q[-1] = Q[-2][:]
        check(det(Q) == 0)
print("Overlap last occupation:", checks, "exact checks")
