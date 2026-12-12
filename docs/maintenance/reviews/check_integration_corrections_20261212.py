#!/usr/bin/env python3
"""Exact negative controls for the corrected conditional calendar/source claims.

Finite rational identities only; this does not supply a physical running law.
"""
from fractions import Fraction
from math import isqrt
import json

checks = 0

def verify(condition):
    global checks
    assert condition
    checks += 1

for depth in range(65):
    total = sum((Fraction(3, 5)**s for s in range(depth+1)), Fraction(0))
    verify(total == Fraction(5, 2)*(1-Fraction(3, 5)**(depth+1)))
    verify(total < Fraction(5, 2))
verify(Fraction(1) == sum((Fraction(3, 5)**s for s in range(1)), Fraction(0)))
verify(not Fraction(1) < Fraction(1))

verify(Fraction(15123, 49729) < Fraction(305, 1000))
verify(Fraction(4)-Fraction(305, 1000)-Fraction(1, 2) > Fraction(319, 100))
verify(Fraction(305, 1000)+Fraction(1, 1000) == Fraction(153, 500))
verify(Fraction(4)/(Fraction(153, 500)) == Fraction(2000, 153))
verify(Fraction(2000, 153) > 13)
verify(1-Fraction(2000, 153) < -12)

# Saturating the positive accumulated drift tests the direction in (27).
for slope in (Fraction(3, 10), Fraction(15123, 49729)):
    for steps in range(1, 65):
        reference = Fraction(7, 3)
        constant = Fraction(5, 7)
        uv = reference + (slope+Fraction(1, 1000))*steps + constant
        verify((uv-reference-constant)/(slope+Fraction(1, 1000)) == steps)
        verify((uv-reference-constant)/(slope+Fraction(1, 1000)) >= 0)

# A logarithmically growing harmonic drift is not uniformly bounded.
for block in range(1, 13):
    shell = sum((Fraction(1, j) for j in range(2**(block-1)+1, 2**block+1)), Fraction(0))
    verify(shell >= Fraction(1, 2))
    full = sum((Fraction(1, j) for j in range(1, 2**block+1)), Fraction(0))
    verify(full >= 1+Fraction(block, 2))

# Agreement of leading exponents does not give bounded-ratio equivalence.
for n in range(1, 65):
    k = n*n
    shifted = k+isqrt(k)
    verify(Fraction(shifted, k) == 1+Fraction(1, n))
    verify(Fraction(3)**(-shifted)/Fraction(3)**(-k) == Fraction(3)**(-n))

# A leading slope does not determine the finite reference intercept.
for n in range(1, 65):
    reference, slope = Fraction(7, 3), Fraction(3, 10)
    uv = slope*n+reference+1
    verify(uv-slope*n == reference+1)
    verify(uv-slope*n != reference)

# The affine generated-source bound also admits an exactly zero output.
generated, envelope = Fraction(0), Fraction(1)
verify(envelope > 0 and abs(generated) <= envelope)
verify(not generated != 0)

print(json.dumps({'status':'PASS','exact_assertions':checks,
 'scope':'finite controls; no physical trajectory or nonvanishing theorem'},indent=2))
