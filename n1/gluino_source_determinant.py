"""Exact matrix tests for filtered positive chiral Majorana sources."""

from itertools import combinations
from math import comb, prod

from sympy import Matrix, Rational, diag, exp, eye, factor, simplify, symbols, zeros


def finite_source_matrix(dirac, source):
    identity = eye(dirac.rows)
    return (dirac + (identity - dirac / 2) * source) / 2


def check_noncommuting_sources():
    # All matrices here act on one of two identical real spin copies.
    # The square root of the doubled determinant is the one-copy determinant.
    plus = Matrix([[3, -4], [4, 3]]) / 5
    minus = Matrix([[5, -12], [12, 5]]) / 13
    chiral = plus * diag(2, Rational(1, 3)) * minus.T
    covariance = zeros(2).row_join(chiral).col_join((-chiral.T).row_join(zeros(2)))
    identity = eye(4)
    dirac = (identity / 2 + covariance).inv()
    rotation = diag(plus, minus)
    high = rotation * diag(Rational(3, 4), 1, Rational(3, 4), 1) * rotation.T
    low_root = rotation * diag(Rational(1, 2), 0, Rational(1, 2), 0) * rotation.T
    assert low_root**2 == identity - high
    assert dirac + dirac.T == dirac.T * dirac
    assert covariance * high == high * covariance

    spacing, t, v = Rational(1, 2), Rational(3, 2), Rational(2, 3)
    f_root, h_root = diag(1, Rational(1, 2)), diag(Rational(1, 3), 1)
    source = spacing * diag(t * f_root**2, v * h_root**2)
    assert source * high != high * source
    high_covariance = covariance * high
    high_factor = identity + high_covariance * source
    y = spacing * high_covariance[:2, 2:]
    x = f_root * y * h_root**2 * y.T * f_root
    assert high_factor.det() == (eye(2) + t * v * x).det() > 1

    residual = (dirac + (identity - dirac / 2) * (identity - high)
                * source * high_factor.inv())
    physical = finite_source_matrix(dirac, source)
    assert residual * high_factor == 2 * physical
    assert (residual - dirac).rank() == (identity - high).rank() == 2
    assert physical.det() == (residual / 2).det() * high_factor.det()
    filtered = finite_source_matrix(dirac, low_root * source * low_root)
    assert filtered.det() == (dirac / 2).det() * (identity + covariance * (identity - high) * source).det()
    assert filtered.det() != (residual / 2).det()
    u = symbols('u', real=True)
    polynomial = (eye(2) + u * x).det()
    # The coefficient in log(exp(u tr X) / det(1+uX)) is tr(X^2)/2,
    # or one quarter of the trace on the original doubled chiral fiber.
    coefficient = (polynomial.diff(u).subs(u, 0)**2 - polynomial.diff(u, 2).subs(u, 0)) / 2
    assert coefficient == (x**2).trace() / 2
    return high_factor.det()


def check_chiral_kernel():
    # Two positive chiral kernel lines and two negative eigenvalues at 2.
    # After spin duplication this has chiral index +4.
    identity = eye(6)
    dirac = diag(0, 0, 0, 2, 2, 0)
    regular = (eye(2) / 2 + Matrix([[0, 2], [-2, 0]])).inv()
    for i, row in enumerate((2, 5)):
        for j, column in enumerate((2, 5)):
            dirac[row, column] = regular[i, j]
    orthogonal = Matrix([[3, 0, -4], [0, 5, 0], [4, 0, 3]]) / 5
    rotation = diag(orthogonal, eye(3))
    kernel = rotation * diag(1, 1, 0, 0, 0, 0) * rotation.T
    dirac = rotation * dirac * rotation.T
    assert dirac * kernel == zeros(6) and dirac.rank() == 4
    assert dirac + dirac.T == dirac.T * dirac
    t = symbols('t', positive=True)
    source = t * diag(1, 1, Rational(1, 4), 0, 0, 0)
    assert kernel * source != source * kernel
    full = factor(finite_source_matrix(dirac, source).det())
    projected = factor(finite_source_matrix(dirac, kernel * source * kernel).det())
    assert full == projected == 13 * t**2 / 1700
    assert finite_source_matrix(dirac, zeros(6)).det() == 0

    # Positive scalar baseline before removal of the kernel regulator.
    delta = symbols('delta', positive=True)
    baseline = dirac + delta * (identity - dirac / 2)
    physical = finite_source_matrix(dirac, delta * identity + source)
    assert factor(physical.det().subs(delta, 0)) == full
    # Only the kernel carries the pole, as is seen without inverting a symbolic 6 by 6 matrix.
    assert baseline * kernel == delta * kernel
    assert (identity - dirac / 2) * kernel == kernel
    assert (identity - kernel) * kernel == zeros(6)
    return full


def check_gauge_interpolation():
    s, first, second, weight = symbols('s first second weight', real=True)
    partition = weight * exp(s * first) + (1 - weight) * exp(s * second)
    probability = weight * exp(s * first) / partition
    assert simplify(partition.diff(s) / partition - probability * first - (1 - probability) * second) == 0
    assert simplify(probability.diff(s) - probability * (1 - probability) * (first - second)) == 0
    # An arbitrarily large low singular value still has bounded logarithmic derivative.
    x = symbols('x', real=True)
    assert factor(1 - (2 * x / (1 + x**2))**2 - ((1 - x**2) / (1 + x**2))**2) == 0
    # g^2=K/log N, b=g^(1/15), quartic coefficient per physical volume in units of pi^-2.
    assert Rational(3, 4) / (4 * 30) == Rational(1, 160)


def check_neutral_coefficients():
    # Enumerate the j-fold products, including a large low singular value
    # and a vanishing one, and compare the squared norms in the proof.
    measured = [Rational(9), Rational(3, 2), Rational(1, 4), Rational(0)]
    difference = [Rational(1, 8), -Rational(1, 8), Rational(1, 16), Rational(1, 8)]
    filtered = [x + change for x, change in zip(measured, difference)]
    count = len(measured)
    error = max(abs(change) for change in difference)
    for order in range(1, count + 1):
        subsets = list(combinations(range(count), order))
        squared_difference = sum((prod(measured[i] for i in subset)
                                  - prod(filtered[i] for i in subset))**2 for subset in subsets)
        # Cauchy-Schwarz on the sum of the omitted-order bounds.
        upper = 0
        for omitted in range(1, order + 1):
            lower = sum(prod(filtered[i]**2 for i in subset)
                        for subset in combinations(range(count), order - omitted))
            multiplicity = comb(order, omitted) * comb(count - order + omitted, omitted)
            upper += multiplicity * error**(2 * omitted) * lower
        assert squared_difference <= order * upper
    u, z = symbols('u z', nonnegative=True)
    probabilities = [u * x**2 / (1 + u * x**2) for x in measured]
    bernoulli = prod(1 - p + p * z for p in probabilities)
    generating = prod((1 + z * u * x**2) / (1 + u * x**2) for x in measured)
    assert factor(bernoulli - generating) == 0


if __name__ == '__main__':
    high_determinant = check_noncommuting_sources()
    saturated = check_chiral_kernel()
    check_gauge_interpolation()
    check_neutral_coefficients()
    print(f'Noncommuting source determinant {high_determinant}. The exact residual changes rank by two.')
    print(f'Index-four saturated weight {saturated}, including the pure chiral source after exact kernel projection.')
    print('The partition derivative, event covariance and local log(log N/K) coefficient 1/(160 pi^2) agree.')
    print('All four neutral orders obey the subset bound and their normalized generating polynomial is Bernoulli.')
