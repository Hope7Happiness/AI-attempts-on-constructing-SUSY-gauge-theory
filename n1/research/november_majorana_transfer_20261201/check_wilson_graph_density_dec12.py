"""Exact dimension costs and short/long Fourier tests on straight graphs."""
from fractions import Fraction as F
from itertools import product
from math import comb
from sympy import Matrix, I, eye, diag, Symbol, cancel


passed = 0


def check(ok):
    global passed
    assert ok
    passed += 1


# Test c_2 = 4/A including the threshold, every remainder and endpoint.
for beta, A in product([F(2), F(18, 7), F(23, 4), F(5)], [4, 7, 15, 25]):
    p = -(-A*beta//1)
    c2 = F(4, A)
    for N in (2*p+1, 3*p+2, 5*p-1, 6*p):
        for L in range(1, N+1):
            q, r = divmod(L, p)
            check((L < A*beta) == (q == 0))
            pieces = [p]*q+([r] if r else [])
            check(sum(pieces) == L and all(0 < v <= p for v in pieces))
            if q:
                check(q*p*2 >= L and len(pieces)-1 <= q)
                charge = len(pieces)-1+F(L, N)
                check(charge <= 2*q)
                check(charge-c2*p*q/beta <= -c2*L/(4*beta))
            else:
                # Exponent in d from the two reflection estimates.
                check((F(L, N)+2+F(L, N))/2 + 3 <= 5)
            for sign in (-1, 1):
                start = N-2
                used = [(start+sign*i-(sign == -1)) % N for i in range(L)]
                check(len(set(used)) == L)
                offset = 0
                joined = []
                for width in pieces:
                    joined += used[offset:offset+width]
                    offset += width
                check(joined == used)

# Exact loss from counting surviving copies for one designated unit bond.
for N in range(3, 70):
    for sign in (-1, 1):
        for origin in range(N):
            endpoints = [2*origin, 2*((origin+sign) % N)]
            total = 0
            for c in range(1, 2*N, 2):
                levels = [(x-c) % (2*N) for x in endpoints]
                if all(0 < y < N for y in levels) or all(N < y < 2*N for y in levels):
                    total += 2
            check(max(0, 1-F(4, N)) <= F(total, 2*N) <= 1)

# Verify the joining operation as a matrix contraction, including inverses.
J = Matrix([[0, 1], [-1, 0]])
g = (3*eye(2)+4*J)/5
h = diag((5+12*I)/13, (5-12*I)/13)
for L in range(1, 15):
    for sign in (-1, 1):
        U = ([g, h, J]*L)[:L]
        if sign < 0:
            U = [v.H for v in reversed(U)]

        def mult(words):
            result = eye(2)
            for w in words:
                result = (result*w).expand()
            return result

        target = mult(U)
        for p in range(1, L+1):
            factors = [mult(U[i:i+p]) for i in range(0, L, p)]
            check(mult(factors) == target)
            for i, j in product(range(2), repeat=2):
                value = sum(factors[0][i, k]*mult(factors[1:])[k, j] for k in range(2))
                check(value.expand() == target[i, j])

for l in range(1, 500):
    check((l+1)**5 <= 120*comb(l+5, 5))
x = Symbol('x')
series = 1/(1-x)
for k in range(1, 6):
    series = cancel((x*series).diff(x))
check(cancel(series-(1+26*x+66*x**2+26*x**3+x**4)/(1-x)**6) == 0)
for r, n in product(range(6), range(7)):
    y, z = F(11, 13), F(1, 31)
    small = (1+26*y+66*y**2+26*y**3+y**4)/(1-y)**6
    long = (1+4*z+z**2)/(1-z)**4
    mass = sum(comb(r, a)*comb(n, b)*(small-1)**a*(long-1)**b
               for a in range(r+1) for b in range(n+1) if a+b)
    check(mass == small**r*long**n-1)
print(f"{passed} finite assertions passed")
