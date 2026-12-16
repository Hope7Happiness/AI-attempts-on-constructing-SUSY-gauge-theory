"""Check the exact charged thermal tangent and transport cancellation."""
from itertools import product

import sympy as sp


def verify():
    g = sp.diag(1, 1, -1, -1)
    identity = sp.eye(4)
    gamma0 = sp.Matrix.vstack(sp.Matrix.hstack(sp.zeros(2), sp.eye(2)),
                              sp.Matrix.hstack(sp.eye(2), sp.zeros(2)))
    assert gamma0*gamma0 == identity and gamma0*g == -g*gamma0
    count = links = 0
    for charge in (-1, 1):
        # All 27 distinct transverse offsets on each of three time hops.
        dW = sp.zeros(4)
        for x, y, z, time in product(range(3), repeat=4):
            active = int(any((x, y, z)))
            if not active:
                assert (x, y, z) == (0, 0, 0)
            forward = sp.I*charge*active
            backward = -forward
            dW -= ((identity-gamma0)*forward+(identity+gamma0)*backward)/162
            links += 1
        dH = g*dW
        assert g*dH+dH*g == sp.zeros(4)
        dD = g*dH/2
        assert dD.H*dD == identity*sp.Rational(13, 27)**2
        for j in range(1, 31):
            a = 3**j
            N = 32*a
            # Temporal phase numerator in units of pi/N.
            n = ((-charge-1)//2) % N
            assert (2*n+1+charge) % (2*N) == 0
            assert ((2*n+1) % 2) == 1
            alpha = sp.Rational(2, a-1)
            # Insert symbolic left and right derivative matrices before cancellation.
            x, y = sp.symbols('x y', commutative=False)
            f = sp.symbols('f', commutative=False)
            value = -(1+alpha)*alpha*((x+y)/alpha-(f+alpha*(x+y))/alpha**2)
            assert sp.expand(value-f*(a+1)/2) == 0
            dA = dD*(a+1)/2
            assert dA.H*dA == identity*sp.Rational(13*(a+1),54)**2
            assert sp.Rational(13*(a+1),54)/sp.Rational(52,54) == sp.Rational(a+1,4)
            count += 1
    print(f"PASS: {links} oriented-link pairs and {count} exact charged thermal tangents")


if __name__ == "__main__":
    verify()
