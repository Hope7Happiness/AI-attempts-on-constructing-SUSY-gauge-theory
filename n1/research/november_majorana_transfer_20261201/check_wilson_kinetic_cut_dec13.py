"""Exact sparse tilt, adjacent-ratio and polar checks. Li Botao, OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(statement):
    global checks
    if not statement:
        raise AssertionError(checks)
    checks += 1


for N in range(36, 323):
    n = 2*(N//8)
    r = N-4*n
    widths = [4]*(n-r)+[5]*r
    check(len(widths) == n and sum(widths) == N and n % 2 == 0)
    check(n**3*125 >= N**3)
    check(N*n**3 == sum(d*n**3 for d in widths))
    check(n**4*sum(d for d in widths)**4 == n**4*N**4)
    for d, k in product((4, 5), range(1, 6)):
        if k <= d:
            marked = sorted(i*d+(1 if i % 2 == 0 else d-1) for i in range(n))
            check(min((y-x) % (n*d) for x, y in zip(marked, marked[1:]+marked[:1])) >= 2)
            check(5**3*d <= 5**4*k)
            check(k*n**4 <= 5*n**4)

for beta, l in product((5, 11, 91, 190), range(1, 79)):
    # Products of the rational lower and upper majorants for exp(u_l).
    lower, upper = F(1), F(1)
    for v in range(1, l+1):
        lower *= 1+F(2*v+1, 2*beta)
        upper *= 1+F(2*v+2, beta)
        # b_{v+1} solves b^2+2(v+1)b/x=1.
        c = F(v+1, beta)
        # Squaring compares b_c with 1/(1+2c) and 1/(1+c).
        check((c + 1/(1+2*c))**2 < 1+c*c < (c+1/(1+c))**2)
    check(lower**4 >= (1+F(l, beta))**l)
    check(upper <= (1+F(l, beta))**(4*l))
    check(sum(2*i+1 for i in range(1, l+1)) == l*(l+2))
    check(sum(2*i+2 for i in range(1, l+1)) == l*(l+2)+l)

# Signed tilts with t=exp(h), and ln(t) between 1-1/t and t-1.
for t in (F(4, 5), F(9, 10), F(1), F(21, 20), F(5, 4)):
    b = (1-1/t)/2
    check(1/(1-2*b) == t)
    check((1-t)/2+b == -(t-1)**2/(2*t))
    for h in (1-1/t, t-1):
        cost = F(3, 4)*(1-t)/2+F(3, 4)*h-F(3, 4)*b
        check(abs(cost) <= 3*b*b)
        check((t-1)*b >= 0)
    check((t-1)**2 <= 7*b*b)

# A nondiagonal orthogonal polar transformation with two diagonal spectra.
def mul(x, y):
    return [[sum(x[i][k]*y[k][j] for k in range(2)) for j in range(2)]
            for i in range(2)]


def tr(x):
    return list(zip(*x))


def diag(a, b):
    return [[a, 0], [0, b]]


def sq(x):
    return sum(t*t for row in x for t in row)


for a, b in ((F(3, 5), F(4, 5)), (F(5, 13), F(12, 13))):
    U = [[a, -b], [b, a]]
    for t in range(1, 9):
        G = mul(U, diag(F(1, 2), F(1, 3)))
        T, S = mul(tr(G), G), mul(G, tr(G))
        check(mul(T, tr(U)) == mul(tr(U), S))
        X = [[F(t), -1], [F(1, 2*t), F(4, 7)]]
        Y = mul(tr(U), X)
        check(sq(X) == sq(Y))
        for M in (T, S):
            E = diag(F(2, 3), F(4, 3))
            D = mul(mul(E, M), E)
            Z = mul(M, mul(E, E))
            A, B = diag(1, 1), diag(1, 1)
            for _ in range(t):
                A, B = mul(A, D), mul(B, Z)
            check(A[0][0]+A[1][1] == B[0][0]+B[1][1])

print("Wilson kinetic cut:", checks, "exact checks")
