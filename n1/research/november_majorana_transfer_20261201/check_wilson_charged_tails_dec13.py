"""Exact charged-tail interpolation and projection identities. OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product
from math import comb

checks = 0


def check(statement):
    global checks
    if not statement:
        raise AssertionError(checks)
    checks += 1


for N in (36, 39, 72, 81, 153, 303, 729):
    q = F(2*N, N-1)
    dual = q/(q-1)
    for a in (F(1, 64), F(1, 48), F(1, 32)):
        theta = 1/(2*N*a)
        check(0 < theta < 1)
        check(theta*a == F(1, 2*N))
        check(1/q == (1-theta)/2+theta*(F(1, 2)-a))
        check(dual*(F(1, 2)+a*theta) == 1)
        check(F(1, 2*N)+1/q == F(1, 2))
        check(2*theta*N == 1/a)
        check(2 <= 1/(F(1, 2)-a) <= 4)
        for r, order in product(range(-2, 3), (1, -1)):
            v = F(N, 3)+order*2*r
            left, right = v/(2*N), F(1, 2)-v/(2*N)
            if order == -1:
                left, right = right, left
            check(left-a >= F(2, N) and right >= F(2, N))
            check(left-a+right == F(1, 2)-a)

# Compressed kinetic powers, tested exactly before taking roots.
def mul(x, y):
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*y)] for row in x]


for n, v in product(range(2, 6), range(2, 9)):
    G = [[(2*i+j+v)%7-3 for i in range(n)] for j in range(n)]
    T = mul(list(zip(*G)), G)
    for j in range(n+1):
        P = [[int(i == k and i >= j) for i in range(n)] for k in range(n)]
        GP = mul(G, P)
        S = mul(mul(P, T), P)
        check(S == mul(list(zip(*GP)), GP))
        M = mul(GP, list(zip(*GP)))
        A, B = S, M
        for _ in range(v):
            check(sum(A[i][i] for i in range(n)) == sum(B[i][i] for i in range(n)))
            A, B = mul(A, S), mul(B, M)

for N in range(36, 221):
    n = 2*(N//8)
    offsets = [4+(i < N-4*n) for i in range(n)]
    origins = {sum(offsets[:i])+1 for i in range(n)}
    check(len(origins) == n and 125*n**3 >= N**3)
    for seed in range(10):
        marked = {j for j in range(N) if (j*N+seed) % 13 < 6}
        count = sum(sum((j+k) % N in marked for j in origins) for k in range(N))
        check(count == n*len(marked))
for n in range(1, 16):
    for p in (F(1, 11), F(2, 7), F(1)):
        check(sum(comb(n, j)*p**j for j in range(n+1)) == (1+p)**n)
for b, A in product((11, 19, 61), (2, 4, 9)):
    for j in range(A*b+1):
        check(F(j*j, b+j) >= F(j*j, (A+1)*b))
        check(F(j*j, A*A*b) <= b)

print("Wilson charged local tails:", checks, "exact checks")
