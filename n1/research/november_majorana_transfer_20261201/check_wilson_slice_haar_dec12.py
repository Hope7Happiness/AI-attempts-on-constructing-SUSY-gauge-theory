"""Exact checks for the signed spatial slice argument."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
from sympy import I, Matrix, Rational, diag, eye

passed = 0
rng = Random(263720)


def check(condition):
    global passed
    assert condition
    passed += 1


# Packing in all three slice directions, checked in the first coordinate frame.
for n, b in product(range(2, 6), range(1, 5)):
    N = n*b
    sites = list(product(range(n), repeat=3))
    times = list(range(0, N-1, 2))
    check(len(times) == N//2)
    check(all((t+1) % N not in times for t in times))
    for a in sorted({1, 2, 4, n, n**2, n**3}):
        edges = rng.sample(sites, a)
        diffs = {tuple((x-y) % n for x, y in zip(i, j)) for i in edges for j in edges}
        check(len(diffs) <= min(a*a, n**3))
        offsets = {((b*x+i) % N, (b*y+j) % N, (b*z+k) % N)
                   for x, y, z in diffs for i in range(1-b, b)
                   for j, k in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))}
        check(len(offsets) <= 10*b*min(a*a, n**3))
        blocked, used = set(), set()
        p = 0
        for u, v, w in product(range(N), repeat=3):
            if (u, v, w) in blocked:
                continue
            p += 1
            blocked.update(((u+x) % N, (v+y) % N, (w+z) % N) for x, y, z in offsets)
            for x, y, z in edges:
                for i in range(b):
                    val = ((u+b*x+i) % N, (v+b*y) % N, (w+b*z) % N)
                    check(val not in used)
                    used.add(val)
        check(p*len(offsets) >= N**3)
        check(30*b*min(a*a, n**3)*p*len(times) >= N**4)


# Nullspace and noncommuting multipliers. The positive eigenvectors have
# eigenvalues 5, 2. The Gauss projection in this finite model has rank 2.
O = eye(3)-Matrix([1, 2, -2])*Matrix([[1, 2, -2]])/Rational(9, 2)
P = O*diag(1, 1, 0)*O.T
T = O*diag(5, 2, 0)*O.T
check(T*P == P*T == T)
G = diag(1, -1, 0)
H = diag(Rational(1, 2), Rational(1, 4), -1)
check(P*G != G*P)
for N in range(4, 15):
    h, r = divmod(N, 2)
    Z = 5**N+2**N
    for j in (-2, -1, 1, 2):
        x = Rational(j, 4)
        for z in (x, I*x):
            M = (eye(3)+z*G)*(eye(3)+z*H)
            direct = eye(3)
            for t in range(N):
                direct = (direct*(M if t in range(0, 2*h, 2) else eye(3))*T).expand()
            L = (T*M*T).expand()
            q = ((T**r*L**h).trace()/Z).expand()
            check(q == (direct.trace()/Z).expand())
            if z == x:
                lower = sum(k**N * (O[:, i].T*M*O[:, i])[0]**h
                            for i, k in enumerate((5, 2)))/Z
                check(q >= lower > 0)
            else:
                check((q*q.conjugate()).expand() <= (1+x*x)**(2*h))


# T_j(i) = i^j c_j. Independently use the binomial closed expression.
prev, cur = 1, 1
for j in range(1, 401):
    check(cur == sum(comb(j, 2*k)*2**k for k in range(j//2+1)))
    check(cur <= 3**j)
    prev, cur = cur, 2*cur+prev

# Exponent split in quarters and a discrete geometric majorant.
for D in range(2, 130):
    for k in (1, D//2, D):
        check(comb(D, k)*k**k <= (3*D)**k)
        for base in (2, 4, 8):
            check(F(base**k*base**(2*k), base**(4*k)) == F(1, base**k))
            check(F(1, base-1) <= 1)
check(1-F(221, 220) == -F(1, 220))
check((1-F(221, 220))/2 == -F(1, 440))

# Signed and ordinary trace measures, tested on the two parity sectors.
for even in range(2, 33):
    for odd in range(1, even):
        for f, g in product((-1, 0, 1), repeat=2):
            signed = F(even*f-odd*g, even-odd)
            ordinary = F(even*f+odd*g, even+odd)
            check(abs(signed-ordinary) <= 2*(F(even+odd, even-odd)-1))
print(f"{passed} finite assertions passed")
