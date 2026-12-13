"""Wilson charged contacts. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# Jordan-Wigner odd operations with a Pauli X or Z on a separate bond.
# A state here is two bit strings (fermion, boson).
def op(i, e, creator, flip, state):
    a, b = state
    if bool(a & (1 << i)) == creator:
        return 0, state
    s = (-1)**((a % (1 << i)).bit_count())
    if flip:
        b ^= 1 << e
    else:
        s *= (-1)**((b >> e) & 1)
    return s, (a ^ (1 << i), b)


def word(A, B, x):
    u, y = op(*B, x)
    v, z = op(*A, y)
    return u*v, z


hits = set()
for i, e, j, h in product(range(3), repeat=4):
    A, B = (i, e, False, True), (j, h, True, False)
    for x in product(range(8), repeat=2):
        a, y = word(A, B, x)
        b, z = word(B, A, x)
        if a and b:
            check(y == z)
        if i != j and e != h:
            check(a+b == 0)
        if a+b:
            hits.add((i == j, e == h))
check(hits == {(False, True), (True, False), (True, True)})

# Exact DFT on Z/4. All real and imaginary coordinates are integers or
# dyadics of modulus < 2^16, so binary64 operations here are exact.
phase = [1, 1j, -1, -1j]


def ft(f, p):
    return sum(phase[p*x % 4]*a for x, a in enumerate(f))/2


for seed in range(11):
    f = [(seed*x+1) % 5-2+1j*(x % 2) for x in range(4)]
    g = [1j*((seed+x) % 3)+x-1 for x in range(4)]
    for z in range(4):
        a = sum(f[x]*g[(x-z) % 4].conjugate() for x in range(4))
        b = sum(phase[-p*z % 4]*ft(f, p)*ft(g, p).conjugate()
                for p in range(4))
        check(a == b)
    for k, l, s in product(range(4), range(4), [-1, 1]):
        a = sum(f[x]*g[y].conjugate()*phase[s*(k+l)*(x-y) % 4]
                for x, y in product(range(4), repeat=2))
        check(a == 4*ft(f, s*(k+l))*ft(g, s*(k+l)).conjugate())

# The two vacuum transitions have different rows. The conjugate
# operation on the second reverses both direction and scalar order.
for d, e in product(range(1, 6), repeat=2):
    r = F(d, d+e)
    for n, j in product(range(5), repeat=2):
        R = [[0, (d-e)*r**n], [e/r**n, 0]]
        Y = [[0, (d+3)*r**j], [-d/r**j, 0]]
        check(R[0][1]*Y[0][1]+Y[1][0]*R[1][0]
              == (d-e)*(d+3)*r**(n+j)-d*e/r**(n+j))

for N in range(3, 11):
    for seed in range(1, 4):
        f = [F((i*seed+1) % 5-2, N) for i in range(N)]
        g = [F((i+seed) % 3-1, N) for i in range(N)]
        if sum(x*x for x in f) > 1:
            continue
        check(sum(x*x for x in g) <= 1)
        for z in range(N):
            v = [abs(f[x]*g[(x-z) % N]) for x in range(N)]
            check(sum(v) <= 1)
            for w in range(N):
                u = [abs(f[y]*g[(y-w) % N]) for y in range(N)]
                for L in range(3):
                    val = sum(v[x]*u[y] for x, y in product(range(N), repeat=2)
                              if min((x-y) % N, (y-x) % N) <= L)
                    check(val <= (2*L+1)*max(map(abs, f))*max(map(abs, g)))
print("Wilson charged contacts:", checks, "exact checks")
