"""Check the continuum algebra and finite-law transport with rationals only."""
from fractions import Fraction as F
from itertools import product
from math import prod

import sympy as sp


def identities():
    B, h, y = sp.symbols("B h y", positive=True)
    speed = 3*B/(B-1)
    assert sp.cancel(speed*sp.diff(B-sp.log(B), B) - 3) == 0
    assert sp.cancel(speed-3-3/B-3/(B*(B-1))) == 0
    assert sp.cancel(-speed/(B-1) + 3/B + 6/B**2
                     + 3*(3*B-2)/(B**2*(B-1)**2)) == 0
    # Match the implicit finite step through two inverse powers.
    increment = h+h*y+(h-h*h/2)*y**2
    assert sp.series(increment-h-sp.log(1+y*increment), y, 0, 3).removeO().expand() == 0
    assert sp.series(sp.log(1+y*increment/(1-y)), y, 0, 3).removeO().expand() == (
        h*y+(2*h-h*h/2)*y**2).expand()
    # Positivity of the derivative after clearing both denominators.
    t = sp.Symbol("t")
    c = sp.symbols("c0:6")
    Z = sum(z*t**(2*j) for j,z in enumerate(c))
    J = t*sp.diff(Z,t)/2
    rhs = sum((i-j)**2*c[i]*c[j]*t**(2*i+2*j)
              for i in range(len(c)) for j in range(i))
    assert sp.expand(t*(sp.diff(J,t)*Z-J*sp.diff(Z,t))-2*rhs) == 0


def verify():
    identities()
    count = 0
    for l in range(1, 6):
        for raw in product((0, 1, 3), repeat=l):
            if not sum(raw):
                continue
            for a0 in (F(1, 71), F(1), F(23, 5)):
                coeff = [F(z, sum(raw)*(2*j-1))/a0**(2*j)
                         for j,z in enumerate(raw, 1)]
                for a in (a0/2, a0, 2*a0, F(1, 9), F(5)):
                    W = [v*a**(2*j) for j,v in enumerate(coeff, 1)]
                    possible = [(a/a0)**(2*j)/(2*j-1) for j in range(1,l+1)]
                    assert min(possible) <= sum(W) <= max(possible)
                    mean = sum(j*v for j,v in enumerate(W,1))/(1+sum(W))
                    assert (2*mean <= 1) == (a <= a0)
                    assert (2*mean == 1) == (a == a0)
                    count += 1
    # Test (5) multiplicatively for signed, non-monotone discrepancies.
    for base in (2, 7, 44):
        for path in product((F(3, 4), F(1), F(5, 4)), repeat=6):
            B, a = F(base), F(1)
            for i, defect in enumerate(path):
                next_B = B + 2 + F(1, B)
                a = a*defect*(B-1)/(next_B-1)
                B = next_B
                assert a == prod(path[:i+1])*(base-1)/(B-1)
                count += 1
    print(f"PASS: six symbolic identities and {count} exact calibration and step cases")


if __name__ == "__main__":
    verify()
