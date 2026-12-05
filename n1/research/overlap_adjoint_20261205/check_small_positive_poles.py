"""Two quaternionic Wilson lines with all sign branches and a coalescing pair."""
from itertools import product

import sympy as sp


def reduced_characteristic():
    z, v, tau, lam = sp.symbols("z v tau lam")
    one = sp.eye(2)
    spin_j = sp.diag(sp.Matrix([[0, 1], [-1, 0]]), sp.Matrix([[0, 1], [-1, 0]]))
    fine = sp.kronecker_product(sp.Matrix([[z+tau, v], [v, -z+2*tau]]), one)
    skew = spin_j*(lam*sp.eye(4)-fine)
    assert skew == -skew.T
    reduced = skew[0, 1]*skew[2, 3] - skew[0, 2]*skew[1, 3] + skew[0, 3]*skew[1, 2]
    assert sp.expand(reduced**2 - (lam*sp.eye(4)-fine).det()) == 0
    assert sp.factor(sp.discriminant(reduced, lam) - ((2*z-tau)**2+4*v**2)) == 0


def signed_product():
    z, v, tau, y, gap = sp.symbols("z v tau y gap", real=True)
    fine = sp.Matrix([[z+tau, v], [v, -z+2*tau]])
    chir = sp.diag(1, -1)
    delta = (2*z-tau)**2 + 4*v**2
    displacement = 2*fine - sp.trace(fine)*sp.eye(2)
    plus = (sp.eye(2) + displacement/gap)/2
    minus = sp.eye(2)-plus
    factors = []
    for sign1, sign2 in product((-1, 1), repeat=2):
        signed = sign1*plus + sign2*minus
        # Real scalar entries act on two identical complex copies.
        matrix = gap**2*((4*y-2)*sp.eye(2) - chir*signed - signed*chir)
        factors.append(sp.factor(matrix.det())**2)
    numerator = sp.factor(sp.prod(factors))
    # Every gap power is even in the sign-symmetric product.
    expected = (gap**2)**12 * (16*y*(y-1))**4 * ((4*y-2)**2*gap**2 - 4*(2*z-tau)**2)**4
    # The two constant-sign branches each contribute the square of a 2-by-2 determinant.
    assert sp.factor(numerator - expected) == 0
    eliminated = expected.subs(gap**2, delta)
    physical = eliminated.subs({tau: 0, z: -3, v: 4})
    assert physical.subs(y, sp.Rational(1, 5)) == physical.subs(y, sp.Rational(4, 5)) == 0
    strip_zero = sp.cancel(physical/y**4)
    assert strip_zero.subs(y, 0) != 0
    assert strip_zero.subs(y, sp.Rational(1, 5)) == 0
    # Two coincident lines on an entire family: use the lowest nonzero tau coefficient.
    coalesced = eliminated.subs({z: 0, v: 0})
    poly = sp.Poly(coalesced, tau)
    low = min(k for (k,), value in poly.terms() if value != 0)
    assert low == 32
    remainder = sp.factor(poly.nth(low))
    assert sp.factor(remainder - 16**8*y**8*(y-1)**8) == 0
    assert sp.cancel(remainder/y**8).subs(y, 0) != 0


if __name__ == "__main__":
    reduced_characteristic()
    signed_product()
    print("Reduced Pfaffian, four sign assignments, nonzero low pole, exact zero "
          "and removal of the common discriminant at the coalescing lines passed.")
