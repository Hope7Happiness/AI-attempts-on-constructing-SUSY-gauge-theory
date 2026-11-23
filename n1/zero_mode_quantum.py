"""Exact zero-mode Pfaffian, Gram integration and normalization."""

from functools import lru_cache

from sympy import (Matrix, Rational, exp, eye, gamma, integrate,
                   kronecker_product, limit, oo, pi, simplify, sqrt, symbols, zeros)
from sympy.physics.matrices import msigma


def pfaffian(matrix):
    """Expand along the first remaining row with exterior-algebra signs."""
    assert matrix.T == -matrix

    @lru_cache(None)
    def minor(indices):
        if not indices:
            return 1
        first, tail = indices[0], indices[1:]
        return sum((-1)**offset * matrix[first, second] *
                   minor(tail[:offset] + tail[offset+1:])
                   for offset, second in enumerate(tail) if matrix[first, second])

    return minor(tuple(range(matrix.rows)))


def check_full_pfaffian():
    matrices = [kronecker_product(msigma(2), msigma(j)) for j in (1, 2, 3)]
    matrices.append(kronecker_product(msigma(1), eye(2)))
    charge = kronecker_product(eye(3), matrices[1]*matrices[3])
    axes = [eye(3)[:, j] for j in range(3)]
    adjoint = [Matrix.hstack(*(v.cross(w) for w in axes)) for v in axes]
    field = Matrix(4, 3, symbols("x0:12"))
    dirac = sum((field[mu,j]*kronecker_product(t, g)
                 for mu, g in enumerate(matrices) for j, t in enumerate(adjoint)), zeros(12))
    assert (pfaffian(charge*dirac)/pfaffian(charge) - 4*(field.T*field).det()).expand() == 0


def check_gram_integration():
    r, b, c, s, T, a = symbols("r b c s T a", positive=True)
    u, v = Matrix([r, 0, 0, 0]), Matrix([b, c, 0, 0])
    gram = Matrix.hstack(u, v).T * Matrix.hstack(u, v)
    total, area = gram.trace(), gram.det()
    kinetic = total*eye(4) - u*u.T - v*v.T
    assert (kinetic.det() - total**2 * area).expand() == 0
    assert kinetic[2:, 2:] == total*eye(2)
    jacobian = Matrix([r*r, r*b, b*b+c*c]).jacobian([r,b,c]).det()
    assert simplify(2*pi**2*r**3 * 4*pi*c**2 / jacobian - 2*pi**3*sqrt(area)) == 0
    # First integrate the nonnegative density in T from 2*sqrt(a) upwards.
    integral_t = integrate(T**(-2), (T, 2*sqrt(a), oo))
    answer = 4*s**6 * 16*pi**6/s**3 * integrate(a*exp(-s*a/2)*integral_t, (a, 0, oo))
    assert simplify(answer - 32*sqrt(2)*pi**Rational(13,2)*s**Rational(3,2)) == 0
    published = simplify(answer.subs(s, 1)/(2*pi)**6)
    assert published == sqrt(8*pi)/4
    # T-density follows directly by integrating the area at fixed T.
    density = 4*sqrt(2/(pi*s)) * (1-(1+s*T**2/8)*exp(-s*T**2/8))/T**2
    raw = 4*s**6 * 16*pi**6/s**3 / T**2 * integrate(a*exp(-s*a/2), (a, 0, T**2/4))
    assert simplify(raw/answer - density) == 0
    assert limit(T**2*density, T, oo) == 4*sqrt(2/(pi*s))
    # A nontrivial convergent negative moment, before the marginal is normalized.
    raw_inverse = 4*s**6 * 16*pi**6/s**3 * integrate(exp(-s*a/2)/8, (a, 0, oo))
    expected = sqrt(s/8) * gamma(1)/(2*gamma(Rational(3,2)))
    assert simplify(raw_inverse/answer - expected) == 0
    return published


if __name__ == "__main__":
    check_full_pfaffian()
    print("Pf(C d(A))/Pf(C) = 4 det(A^T A) on all twelve indeterminates.")
    print("Published normalization Z_4,2 =", check_gram_integration())
    print("Exact Gram measure, quadratic flat-direction tail and inverse moment passed.")
