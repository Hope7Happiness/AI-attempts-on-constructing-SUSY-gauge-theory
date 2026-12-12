#!/usr/bin/env python3
"""Exact tests of the equal-time contact, two spectral orders and Fourier grid."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb

counts = Counter()


def ok(name, value):
    if not value:
        raise AssertionError(name)
    counts[name] += 1


def lin(u, v, c=1):
    out = u.copy()
    for i, a in v.items():
        out[i] = out.get(i, 0)+c*a
    return {i: a for i, a in out.items() if a}


def row(i, create, state):
    out = {}
    for z, a in state.items():
        if ((z >> i) & 1) != create:
            out[z ^ (1 << i)] = a*(-1)**bin(z & ((1 << i)-1)).count("1")
    return out


# A positive non-diagonal multiplication on the 4-mode Fock space.
# Its nontrivial action in one-particle degree couples disjoint sites.
def B(state, inverse=False):
    a, b = state.get(1, 0), state.get(2, 0)
    out = {i: x for i, x in state.items() if i not in (1, 2)}
    if inverse:
        u, v = F(3*a-b, 5), F(-a+2*b, 5)
    else:
        u, v = 2*a+b, a+3*b
    return lin(out, {1: u, 2: v})


def joint(a, b, state):
    s = state
    for i, c in (b, a):
        if c:
            s = row(i, c, s)
    s = B(s)
    for i, c in (b, a):
        if not c:
            s = row(i, c, s)
    return {z: (-1)**(a[1]*(1-b[1]))*v for z, v in s.items()}


def left(a, s):
    return s if a[1] else row(*a, s)


def right(a, s):
    return row(*a, s) if a[1] else s


def conjugated(a, s):
    return B(left(a, B(s)), True)


def mark(a, s):
    return conjugated(a, right(a, s))


nonzero = set()
for i, j, x, y, z in product(range(4), range(4), range(2), range(2), range(16)):
    a, b, s = (i, x), (j, y), {z: 1}
    ok("positive inverse", B(B(s), True) == s)
    true = B(joint(a, b, s), True)
    diff = lin(mark(a, mark(b, s)), true, -1)
    u = right(b, s)
    comm = lin(right(a, conjugated(b, u)), conjugated(b, right(a, u)), -(-1)**(x*(1-y)))
    ok("coherent subtraction", diff == conjugated(a, comm))
    if diff:
        nonzero.add((i == j, x, y))
    ok("exterior order", true == lin({}, B(joint(b, a, s), True), -1))
ok("offsite correction witnessed", (False, 1, 0) in nonzero)
ok("onsite correction witnessed", (True, 1, 0) in nonzero)

# Polarizing complex amplitudes, with the adjoint in the second slot.
for x, y, u, v in product(range(-3, 4), repeat=4):
    z, h = complex(x, y), complex(u, v)
    def norm(a):
        return a.real**2+a.imag**2
    cross = (norm(z+h)-norm(z-h)+1j*(norm(z+1j*h)-norm(z-1j*h)))/4
    ok("polarization", cross == z*h.conjugate())

for n in range(3, 29):
    for i, j in product((1, 2, 5), repeat=2):
        a, b = i**n, j**n
        r = F(j, i)
        for t in range(n):
            coeff = (a+b)*r**t/(1+r**n)
            ok("thermal product", coeff == i**(n-t)*j**t)
            ok("mass bound", 0 <= coeff <= a+b)
            if t:
                ok("reversed order", coeff == (a+b)*(1/r)**(n-t)/(1+(1/r)**n))

# A shifted temporal sum multiplies a full-period alias by (-1)^alias.
# Verify cancellation for both shifts using doubled cyclotomic exponents:
# sum over u^k, u of order 2N, step 2t. A nontrivial geometric sum vanishes.
for n in range(3, 29):
    for t in range(-2*n, 2*n+1):
        for shift in (0, 1):
            phases = Counter(((2*a+shift)*t) % (2*n) for a in range(n))
            if t % n:
                rotated = Counter({(m+2*t) % (2*n): k for m, k in phases.items()})
                ok("zero Fourier mode sum", phases == rotated and (2*t) % (2*n) != 0)
            else:
                ok("alias", phases == Counter({n*((t//n)*shift % 2): n}))
    for p in range(n):
        ok("loop bijection", sorted((p-a) % n for a in range(n)) == list(range(n)))
        for z in range(n):
            ok("opposite momenta", all(((p-a) % n*z+a*z-p*z) % n == 0 for a in range(n)))
    # Exact number of triples at fixed Manhattan radius on Z^3.
    for r in range(1, min(6, (n+1)//2)):
        count = sum(sum(min(a, n-a) for a in xyz) == r for xyz in product(range(n), repeat=3))
        ok("periodic shell", count == sum(comb(3, k)*2**k*comb(r-1, k-1)
                                          for k in range(1, min(3, r)+1)))
print(dict(counts))
print("Total", sum(counts.values()))
