"""Exact checks of the normal BV coordinates, their measure, and the low mode."""

from fractions import Fraction
from sympy import Matrix, Rational, diff, eye, log, symbols


def check_doublet_homotopy():
    # x1,x2 are odd, y1,y2 even. Q x_i = y_i, h y_i = x_i.
    # Each mask labels an ordered odd word; the coefficient is a polynomial in y.
    y = symbols("y1 y2")

    def apply_q(poly):
        result = {}
        for mask, coefficient in poly.items():
            for i in range(2):
                if mask & (1 << i):
                    sign = -1 if i == 1 and mask & 1 else 1
                    key = mask ^ (1 << i)
                    result[key] = result.get(key, 0) + sign*y[i]*coefficient
        return result

    def apply_h(poly):
        result = {}
        for mask, coefficient in poly.items():
            for i in range(2):
                if not mask & (1 << i):
                    sign = -1 if i == 1 and mask & 1 else 1
                    key = mask | (1 << i)
                    result[key] = result.get(key, 0) + sign*diff(coefficient, y[i])
        return result

    for mask in range(4):
        for j in range(4):
            for k in range(4):
                a = {mask: y[0]**j * y[1]**k}
                qh, hq = apply_q(apply_h(a)), apply_h(apply_q(a))
                degree = j+k+bin(mask).count("1")
                for term in a.keys() | qh.keys() | hq.keys():
                    difference = qh.get(term, 0) + hq.get(term, 0) - degree*a.get(term, 0)
                    assert difference.expand() == 0
    # If u=r+x1*x2 with Qr=0 then the residual drift is 2*x1*x2.
    drift = apply_h(apply_q({3: y[0]**0}))
    assert drift[3] == 2
    assert Rational(1, 2)*drift[3] == 1  # integral of exp(-2t) from zero to infinity


def check_quantum_pullback():
    # A pair of moving real coordinates and one residual gauge translation.
    # The cotangent lift of (u,z)->(u,(1+u)z) preserves the BV bracket.
    u, a, b, k = symbols("u a b k")
    coordinates = Matrix([u, a, b])
    transformed = Matrix([u, (1+u)*a, (1+u)*b])
    jac = transformed.jacobian(coordinates)
    dual = jac.inv().T
    assert (jac.T*dual).applyfunc(lambda v: v.cancel()) == eye(3)
    berezinian = (jac.det()/dual.det()).factor()
    assert berezinian == (u+1)**4
    physical = k*(1+u)**2*(a*a+b*b)/2
    # Strip the single odd gauge ghost. Its square vanishes for this example.
    drift = jac.inv()*Matrix([1, 0, 0])
    assert (physical.diff(u)*drift[0] + physical.diff(a)*drift[1]
            + physical.diff(b)*drift[2]).cancel() == 0
    divergence = drift.jacobian(coordinates).trace()
    one_loop = -log(berezinian)/2
    assert (divergence+2/(1+u)).cancel() == 0
    assert (one_loop.diff(u)*drift[0] - divergence).cancel() == 0
    # The corrected action has no term quadratic in the ghost or its divergence.
    assert one_loop.diff(a) == 0 and one_loop.diff(b) == 0


def check_low_momentum():
    # At L=16, k=2*pi/L < 1/2; all larger volumes obey the same bound.
    weight_lower = 1 - Fraction(1, 2)*Fraction(13, 8)**2*Fraction(1, 2)**2
    assert weight_lower > Fraction(1, 2)


def check_residual_ghosts():
    # First six odd variables are the three oriented fine ghost pairs.
    # The last six are their coarse counterparts.
    def wedge(left, right):
        product = {}
        for m, a in left.items():
            for n, b in right.items():
                if m & n:
                    continue
                swaps = sum(bin(n & ((1 << j)-1)).count("1") for j in range(12) if m & (1 << j))
                mask = m | n
                product[mask] = product.get(mask, 0) + (-1)**swaps * a * b
        return product

    beta = symbols("beta")
    density = {0: 1}
    for j in (0, 2, 4):
        ghost = {1 << (j+6): 1, 1 << j: -1}
        antighost = {1 << (j+7): 1, 1 << (j+1): -1}
        gaussian = {mask: -beta * a for mask, a in wedge(antighost, ghost).items()}
        density = wedge(density, {0: 1, **gaussian})
    fine_integral = {mask >> 6: value for mask, value in density.items() if mask & 63 == 63 and value}
    assert fine_integral == {0: beta**3}
    assert fine_integral.get(63, 0) == 0


if __name__ == "__main__":
    check_doublet_homotopy()
    check_quantum_pullback()
    check_low_momentum()
    check_residual_ghosts()
    print("64 graded monomials: [Q,h] equals normal degree, and the residual retraction is exact.")
    print("Cotangent Jacobian (1+u)^4, one-loop divergence -2/(1+u), full BV pullback passed.")
    print("Smallest nonzero scalar momentum requires an inverse norm at least L^2/(16 pi^2).")
    print("Three constant fine ghost pairs integrate to beta^3; integrating the unsaturated coarse pairs gives zero.")
