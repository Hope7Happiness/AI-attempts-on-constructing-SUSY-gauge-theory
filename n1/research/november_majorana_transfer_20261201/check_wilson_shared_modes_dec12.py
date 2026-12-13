"""Exact shared-mode, noncommuting moment and packing checks."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from sympy import Matrix, Rational, zeros, eye, diag, kronecker_product as kron

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


# Overlapping CAR rows share modes. Their anticommutator gives the nonzero
# term in the product of two ordered projections onto an empty mode.
a = Matrix([[0, 1], [0, 0]])
c = [kron(a, eye(2)), kron(diag(1, -1), a)]
u = c[0]
v = (3*c[0]+4*c[1])/5
P, Q = u*u.H, v*v.H
check(u.H*v+v*u.H == Rational(3, 5)*eye(4))
check(P*Q == -u*v*u.H*v.H+Rational(3, 5)*u*v.H)
check(P**2 == P and Q**2 == Q and P*Q != Q*P)
check(P*Q+Q*P != -2*u*v*u.H*v.H)
check((P+Q)**2 == P+Q+P*Q+Q*P)


# A matrix sign example with the same rows and an exactly repeated copy.
# Check the Taylor coefficients of the exponential under all projections.
ops = (2*P-eye(4), 2*Q-eye(4), 2*P-eye(4))
p = len(ops)
signs = list(product((-1, 1), repeat=p))
A = {s: sum((x*a for x, a in zip(s, ops)), zeros(4)) for s in signs}
power = {s: eye(4) for s in signs}


def character(s, mask):
    val = 1
    for i, x in enumerate(s):
        if (mask >> i) & 1:
            val *= x
    return val


def counts(degree, slots):
    if slots == 1:
        yield (degree,)
    else:
        for i in range(degree+1):
            for suffix in counts(degree-i, slots-1):
                yield (i,)+suffix


for degree in range(10):
    walsh = {m: sum((character(s, m)*power[s] for s in signs),
                    zeros(4))/len(signs) for m in range(1 << p)}
    for s in signs:
        check(sum((character(s, m)*w for m, w in walsh.items()), zeros(4))
              == power[s])
    for S in range(1 << p):
        free = [i for i in range(p) if not ((S >> i) & 1)]
        bound = 0
        for ns in counts(degree, p):
            if any(ns[i] == 1 for i in free):
                continue
            number = factorial(degree)
            for n in ns:
                number //= factorial(n)
            bound += number
        for s in signs:
            fiber = [t for t in signs if all(x == y or not ((S >> i) & 1)
                                           for i, (x, y) in enumerate(zip(t, s)))]
            avg = sum((power[t] for t in fiber), zeros(4))/len(fiber)
            check(avg == sum((character(s, m)*w for m, w in walsh.items()
                              if not m & ~S), zeros(4)))
            check(all(abs(x) <= bound for x in avg))
        check(degree >= S.bit_count() or walsh[S] == zeros(4))
        check(all(abs(x) <= 2**S.bit_count()*bound for x in walsh[S]))
    power = {s: power[s]*A[s] for s in signs}

# Exact multiplicities from distributing labels over alternating time slices.
for p, h in product(range(1, 14), range(1, 22)):
    poly = [1]
    for _ in range(h):
        new = [0]*(len(poly)+p)
        for j, c in enumerate(poly):
            for k in range(p+1):
                new[j+k] += c*comb(p, k)
        poly = new
    check(sum(poly) == 2**(p*h))
    for k, n in enumerate(poly):
        check(n == comb(p*h, k))
        check(n == poly[p*h-k])

# Translation invariance of a spatial subspace without support separation.
for N in range(4, 32, 2):
    rows = [Matrix([[1]*N]), Matrix([[(-1)**j for j in range(N)]])]
    stack = Matrix.vstack(*rows)
    for i in range(N):
        shift = stack[:, i:].row_join(stack[:, :i])
        check(shift == diag(1, (-1)**i)*stack)
        check(Matrix.vstack(stack, shift).rank() == 2)

# Keeping the packing and volume factors separate at odd period.
for b, n, p in product((3, 4, 5, 27, 128, 729), range(2, 16), range(1, 21)):
    N = b*n
    h = N//2
    D = h*p
    check(F(N**4, 3*b) <= D*F(N**3, p*b) <= F(N**4, 2*b))
    check(F(D, p) == h)
print(f"{passed} finite assertions passed")
