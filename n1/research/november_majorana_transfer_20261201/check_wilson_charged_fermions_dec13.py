"""Exact conditional Wilson Fock diagnostics. Li Botao, OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# Binary Fock basis. A signed image is an index and a coefficient.
def row(x, i, create):
    if (x >> i) % 2 == create:
        return x, 0
    return x ^ (1 << i), (-1)**((x % (1 << i)).bit_count())


def entry(x, y, word):
    value = 1
    for i, create in reversed(word):
        x, c = row(x, i, create)
        value *= c
    return value*int(x == y)


def wick(word):
    if not word:
        return 1
    return sum((-1)**(j-1)*entry(0, 0, (word[0], word[j])) *
               wick(word[1:j]+word[j+1:]) for j in range(1, len(word)))


for i, j, x, ci, cj in product(range(6), range(6), range(64), range(2), range(2)):
    y = x ^ (1 << i) ^ (1 << j)
    ab = ((i, ci), (j, cj))
    check(entry(x, y, ab)+entry(x, y, ab[::-1]) == int(i == j and ci != cj))
for w in product(list(product(range(3), range(2))), repeat=4):
    check(entry(0, 0, w) == wick(w))

for h in range(2, 10):
    # beta=h^16. Split at beta^(-1/16) and retain all low modes.
    check(F(1, h**3) + h*F(1, h**4) == 2*F(1, h**3))
    for N in range(12, 130):
        m = N//h
        count = (2*m+1)**3
        check(F(count, N**3) <= (F(2, h)+F(1, N))**3)
        check(F(count, N**3) <= 8*(F(1, h)+F(1, N))**3)


def pairing(y, A, z):
    return sum(y[i].conjugate()*A[i][j]*z[j] for i, j in product(range(3), repeat=2))


def trace(A):
    return sum(A[i][i] for i in range(3))


def mul(A, B):
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*B)] for row in A]


def adj(A):
    return [list(row) for row in zip(*A)]


def power(n):
    return [[F(1, (1+i)**n)*int(i == j) for j in range(3)] for i in range(3)]


def prod(*args):
    a = args[0]
    for b in args[1:]:
        a = mul(a, b)
    return a


for t in range(1, 13):
    y = (t, 1+2j, 1j*t)
    z = (1+1j, t-2j, 3)
    A = [[(i-j)*t+1 for j in range(3)] for i in range(3)]
    mixed = 0
    for w in (1, 1j, -1, -1j):
        x = [a+w*b for a, b in zip(y, z)]
        mixed += w.conjugate()*pairing(x, A, x)
    # Small integral Gaussian entries, exact in the binary format.
    check(mixed == 4*pairing(y, A, z))
    R = [[i+2*j+t for j in range(3)] for i in range(3)]
    S = [[i*t-j-1 for j in range(3)] for i in range(3)]
    for b in range(1, 10):
        X = prod(power(t), R, power(b))
        Y = prod(power(t), S, power(b))
        check(trace(prod(adj(Y), A, X)) ==
              trace(prod(adj(S), power(t), A, power(t), R, power(2*b))))
        check(trace(prod(Y, A, adj(X))) ==
              trace(prod(S, power(b), A, power(b), adj(R), power(2*t))))

print("Wilson charged fermions:", checks, "exact checks")
