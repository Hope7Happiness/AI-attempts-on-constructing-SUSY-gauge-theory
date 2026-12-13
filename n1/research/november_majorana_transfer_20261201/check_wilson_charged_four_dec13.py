"""Exact Wilson four-current traces. Li Botao and OpenAI Codex GPT-6 /root."""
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


def power(v, n):
    return diag([t**n for t in v])


# Eigenvalues are squares of rationals, so the doubled exponents
# below implement half-integer time exactly.
v = [F(1), F(2, 3), F(4, 5)]
S1 = [[1, 2, 0], [2, 3, -1], [1, 0, 4]]
S2 = [[1, 0, -2], [3, 5, 2], [3, 1, 4]]
A1 = [[0, 2, -1], [-2, 3, 1], [2, 1, -4]]
A2 = [[1, 2, 3], [5, -1, 2], [4, 0, -3]]
for N in [42, 48, 54]:
    Z = sum(t**(2*N) for t in v)
    for d, g1, g2 in product([3, 4, 5], [4, 7, 14], [5, 7, 13]):
        h = N-g1-g2-d
        check(h >= 3)
        X1 = prod(power(v, 2*g1), S1, power(v, N-2*g1))
        X2 = prod(power(v, 2*g2), S2, power(v, N-2*g2))
        J1 = prod(power(v, 2*g1+d), S1, power(v, N-2*g1-d))
        J2 = prod(power(v, 2*g2+d), S2, power(v, N-2*g2-d))
        check(X1 == prod(power(v, -d), J1, power(v, d)))
        check(X2 == prod(power(v, -d), J2, power(v, d)))
        check(inner(J1, J2) == inner(S1, prod(power(v, 2*(N-h)), S2, power(v, 2*h))))
        Q = prod(power(v, 2*g1), adj(A1), power(v, 2*d), A2,
                 power(v, 2*g2), S2, power(v, 2*h))
        B1, B2 = mul(A1, X1), mul(A2, X2)
        test = sum(B1[i][j]*B2[i][j]*(v[i]/v[j])**(2*d)
                   for i, j in product(range(3), repeat=2))
        check(test/Z == inner(S1, Q)/Z)
        C = prod(power(v, 2*d), A2, power(v, 2*(N-d)))
        val = sum(A1[i][j]*A2[i][j]*(v[i]**(2*N)+v[j]**(2*N))
                  * (v[i]/v[j])**(2*d)/(1+(v[i]/v[j])**(2*N))
                  for i, j in product(range(3), repeat=2))
        check(val == inner(A1, C))

for a, b in product(range(1, 16), repeat=2):
    u, x = F(a, 90), F(b, 50)
    if u+x < F(1, 2):
        check((u+x/2)+(F(1, 2)-x/2-u) == F(1, 2))
        check(x/2+(F(1, 2)-x-u) == F(1, 2)-x/2-u)

# Four phases, Gaussian integers only.
for x, y, z, w in product([0, 1, 2+1j, -2j], repeat=4):
    check(sum(t.conjugate()*(x+t*y).conjugate()*(z+t*w)
              for t in (1, -1, 1j, -1j)) == 4*x.conjugate()*w)

for s, a in product(range(1, 12), range(1, 9)):
    def L(x):
        return a*(x-27)**4+3*x*x-61*x

    def dL(x):
        return 4*a*(x-27)**3+6*x-61

    total = 0
    for j in range(13, 47):
        start = L(j+s)+L(j-s)-2*L(j)
        total += start
        for q in range(-s, s+1):
            check(0 <= L(j+q)-L(j)-q*dL(j) <= start)
    check(total == sum(L(47+r)-L(47-s+r)-L(13+r)+L(13-s+r)
                       for r in range(s)))
    check(0 <= total <= 2*s*s*max(abs(dL(x)+61) for x in (13-s, 46+s)))
print("Wilson charged four:", checks, "exact checks")
