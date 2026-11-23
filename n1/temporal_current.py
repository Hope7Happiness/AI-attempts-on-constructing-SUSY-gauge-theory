"""Exact checks of the temporal force kernel and its spectral contact subtraction."""

from math import factorial

from sympy import I, LeviCivita, Matrix, Poly, Rational, diag, diff, eye, factor
from sympy import kronecker_product, series, simplify, sqrt, symbols, zeros
from sympy.physics.matrices import msigma


def check_curvature_and_evolution():
    pauli = tuple(msigma(j) for j in (1, 2, 3))
    gamma = tuple(kronecker_product(pauli[0], m) for m in pauli)
    time_gamma = kronecker_product(pauli[1], eye(2))
    time_color = kronecker_product(eye(3), time_gamma)
    gamma5 = gamma[0] * gamma[1] * gamma[2] * time_gamma

    # Each adjoint matrix is obtained from [T_j,T_k] in the Pauli metric.
    adjoint = [Matrix(3, 3, lambda row, col: LeviCivita(axis, col, row))
               for axis in range(3)]
    spatial_dirac = sum((kronecker_product(m, g) for m, g in zip(adjoint, gamma)), zeros(12))
    magnetic_rows, electric_rows = [], []
    for color in range(3):
        magnetic_rows.append(sum((adjoint[j][color, k] * gamma[j] * gamma[k]
                                  for j in range(3) for k in range(j + 1, 3)), zeros(4)))
        electric_rows.append(time_gamma * gamma[color])
    magnetic, electric = Matrix.vstack(*magnetic_rows), Matrix.vstack(*electric_rows)
    force_direction = Matrix.vstack(*gamma)
    assert electric == magnetic * gamma5
    assert magnetic.H * magnetic == 3 * eye(4)

    q, slope, second = symbols("q qprime qsecond", real=True)
    curvature = q**2 * magnetic + slope * electric
    force = time_color * (2 * q * slope * magnetic + second * electric)
    force += q * spatial_dirac * curvature
    assert (force - (second - 2 * q**3) * force_direction).applyfunc(simplify) == zeros(12, 4)

    evolution = -time_color * spatial_dirac
    assert evolution == evolution.H
    levels = (-2, -1, 1, 2)
    projectors = {}
    for level in levels:
        projection = eye(12)
        for other in levels:
            if level != other:
                projection = projection * (evolution - other * eye(12)) / (level - other)
        assert projection.H == projection and projection**2 == projection
        assert evolution * projection == level * projection and projection.trace() > 0
        projectors[level] = projection
    assert sum(projectors.values(), zeros(12)) == eye(12)
    assert max(abs(level) for level in projectors) == 2

    def transport(exponential):
        return sum((exponential**level * proj for level, proj in projectors.items()), zeros(12))

    source_q, source_slope = symbols("source_q source_slope", real=True)
    source = source_q**2 * magnetic + source_slope * electric
    # The two exponentials are of the forward phase integral and the full period.
    for segment, period in ((Rational(3, 2), Rational(2)), (Rational(6, 5), Rational(7, 3)),
                            (Rational(7, 4), Rational(7, 2))):
        monodromy = transport(period)
        periodic_inverse = (eye(12) - monodromy).inv()
        assert periodic_inverse - monodromy * periodic_inverse == eye(12)
        assert transport(period / segment) * transport(segment) == monodromy
        kernel = transport(segment) * periodic_inverse * time_color
        trace = (force.H * kernel * source).trace() / 4
        exponential_delta = segment**2 / period
        cosh_delta = (exponential_delta + 1 / exponential_delta) / 2
        sinh_delta = (exponential_delta - 1 / exponential_delta) / 2
        expected = 3 * (second - 2 * q**3) / (period - 1 / period)
        expected *= source_q**2 * cosh_delta - source_slope * sinh_delta
        assert factor(trace - expected) == 0


def circle_mean(poly, cosine, sine):
    """Uniform angular means of polynomials in cosine and sine."""
    total = 0
    for (cosine_power, sine_power), coefficient in Poly(poly, cosine, sine).terms():
        if cosine_power % 2 or sine_power % 2:
            continue
        i, j = cosine_power // 2, sine_power // 2
        moment = Rational(factorial(2 * i) * factorial(2 * j),
                          4**(i + j) * factorial(i) * factorial(j) * factorial(i + j))
        total += coefficient * moment
    return total


def check_time_origin_average():
    c, u, ch, sh = symbols("c u cosh sinh", real=True)
    integrand = (c / 2 - (1 - c / 2)**3 / 128) * ((1 + c / 2)**2 * ch - 8 * u * sh)
    paired = (integrand + integrand.subs(c, -c)) / 2
    even_cosine = c**2 / 2 - (1 - c**2 / 4)**2 / 128
    even_sine = (1 + 3 * c**2 / 4) / 16
    assert factor(paired - even_cosine * ch - even_sine * u * sh) == 0
    lower = circle_mean(c**2 / 2, c, u) - Rational(8, 7 * 128)
    assert lower == Rational(27, 112) > Rational(653, 3584)

    degree = 8
    cosh_series = sum((u / 8)**n / factorial(n) for n in range(0, degree + 1, 2))
    sinh_series = sum((u / 8)**n / factorial(n) for n in range(1, degree + 1, 2))
    finite_mean = circle_mean(even_cosine * cosh_series + even_sine * u * sinh_series, c, u)
    # Both coefficient magnitudes are below one. Sum the two exponential tails
    # after replacing factorial(n) by factorial(degree+1) and |u| by one.
    error = Rational(16, 7 * 8**(degree + 1) * factorial(degree + 1))
    assert lower < finite_mean - error < finite_mean + error
    return finite_mean, error


def check_zero_mean_pole():
    c, u = symbols("c u", real=True)
    second_cosine, second_sine = 2 * c**2 - 1, 2 * u * c
    force = c + 2 * second_cosine
    first = c - second_cosine / 2
    slope = u - second_sine
    assert circle_mean(force * (first**2 - 4 * u * slope), c, u) == Rational(13, 4)
    ratio = Rational(1, 64)
    exponential_bound = Rational(16, 15)
    bracket_cost = exponential_bound * (Rational(9, 4) * 4**2 / 2 + Rational(2 * 4**3, 6))
    assert bracket_cost < 43
    total_cost = 3 * 43 + Rational(27, 4) * (Rational(41, 4) + 43 * ratio**2)
    assert total_cost < 200 and Rational(13, 4) - 200 * ratio**2 > 3


def check_momentum_subtraction():
    p = symbols("p", real=True)
    gamma = Matrix([[0, 1], [1, 0]])
    hermitian = diag(3, -1)
    shifted = hermitian - p * gamma
    radius = sqrt(4 + p**2)
    high = (eye(2) + (shifted - eye(2)) / radius) / 2
    # |p|<=1 keeps one level above 5/2 and the other below 3/2 in modulus.
    # Any smooth cutoff equal to one and zero on these regions gives this projector.
    assert (high**2 - high).applyfunc(simplify) == zeros(2)
    assert (shifted * high - (1 + radius) * high).applyfunc(simplify) == zeros(2)
    quotient = high / (1 + radius)
    direct = -hermitian * quotient
    moved = -high - p * gamma * quotient
    assert (direct - moved).applyfunc(simplify) == zeros(2)
    assert (direct + high + p * quotient * gamma).subs(p, 1).applyfunc(simplify) != zeros(2)

    column = Matrix([1, 2])
    entry = (column.T * direct * column)[0]
    expansion = series(entry, p, 0, 5).removeO().expand()
    cubic = sum(expansion.coeff(p, j) * p**j for j in range(4))
    assert cubic.subs(p, 0) == -1 and expansion.coeff(p, 4) != 0
    weights = (1, -4, 6, -4, 1)
    shifts = (2, 1, 0, -1, -2)
    assert sum(w * cubic.subs(p, s * p) for w, s in zip(weights, shifts)).expand() == 0
    fourth = sum(w * expansion.subs(p, s * p) for w, s in zip(weights, shifts)).expand()
    assert fourth == 24 * expansion.coeff(p, 4) * p**4
    return cubic, expansion.coeff(p, 4)


def check_site_contact():
    spin_x, spin_y, chirality = (msigma(axis) for axis in (1, 2, 3))
    fine_gamma = diag(spin_x, spin_x, spin_x)
    site_chirality = diag(chirality, chirality)
    base = diag(zeros(2), 2 * I * spin_y, 3 * I * spin_x)
    high_projector = diag(0, 0, 1, 1)
    cases = ((0, 1), (Rational(1, 32), (3 + 4 * I) / 5),
             (-Rational(1, 12), (5 - 12 * I) / 13))
    for momentum, phase in cases:
        # The Schur identity holds for independent real Dirac shifts and unit
        # block phases. Exact rational points also test the off-diagonal products.
        block = (3 * eye(2) / 5).row_join(4 * phase * eye(2) / 5).row_join(zeros(2))
        block = block.col_join(zeros(2, 4).row_join(eye(2)))
        fine = base + I * momentum * fine_gamma
        gapped = (fine + 2 * block.H * block).inv()
        site = (2 * eye(4) - 4 * block * gapped * block.H).applyfunc(simplify)
        hermitian = site_chirality * site
        assert hermitian.H == hermitian
        squared = (hermitian**2).applyfunc(simplify)
        assert squared == diag(squared[0, 0] * eye(2), squared[2, 2] * eye(2))
        assert 0 <= squared[0, 0] < Rational(1, 4) and squared[2, 2] > 1
        high_quotient = diag(zeros(2), hermitian[2:, 2:].inv())
        assert hermitian * high_quotient == high_projector
        high_inverse = gapped + 4 * gapped * block.H * high_quotient * site_chirality * block * gapped
        product = eye(6) - 2 * block.H * site_chirality * (
            eye(4) - high_projector) * site_chirality * block * gapped
        assert (fine * high_inverse - product).applyfunc(simplify) == zeros(6)
        assert (-base * high_inverse + product -
                I * momentum * fine_gamma * high_inverse).applyfunc(simplify) == zeros(6)
        assert (gapped * block.H * block - block.H * block * gapped).applyfunc(simplify) != zeros(6)
        if momentum == 0:
            assert hermitian[:2, :2] == zeros(2) and fine.det() == 0
        else:
            low_quotient = (eye(4) - high_projector) * hermitian.inv()
            low_inverse = 4 * gapped * block.H * low_quotient * site_chirality * block * gapped
            assert (high_inverse + low_inverse - fine.inv()).applyfunc(simplify) == zeros(6)


def check_fixed_field_subtraction():
    # On a length-2pi circle W has Fourier coefficients 1,2 at j,j+1.
    # The tests have unequal modes 2,1. Only the cross term survives.
    # A smooth plateau cutoff may agree with z^2/(1+z^2) near z=-3/4.
    inverse_scale, z = symbols("x z", real=True)
    mode = 3 / (4 * inverse_scale)
    input_level = -(mode + 1) * inverse_scale
    cutoff = z**2 / (1 + z**2)
    quotient = z / (1 + z**2)

    def shifted_taylor(function, degree):
        return sum((-inverse_scale)**j * diff(function, z, j).subs(z, input_level) / factorial(j)
                   for j in range(degree + 1))

    output_level = input_level - inverse_scale
    direct = -2 * mode * cutoff.subs(z, output_level) / (mode + 2)
    by_parts = -2 * cutoff.subs(z, output_level) - 4 * inverse_scale * quotient.subs(z, output_level)
    assert factor(direct - by_parts) == 0
    local = -2 * shifted_taylor(cutoff, 3) - 4 * inverse_scale * shifted_taylor(quotient, 2)
    normalized_error = factor((direct - local) / inverse_scale**4)
    leading = normalized_error.subs(inverse_scale, 0)
    assert leading.is_Rational and leading != 0
    assert direct.subs(inverse_scale, Rational(1, 64)) != 0
    return leading


if __name__ == "__main__":
    check_curvature_and_evolution()
    mean, error = check_time_origin_average()
    check_zero_mean_pole()
    cubic, quartic_coefficient = check_momentum_subtraction()
    check_site_contact()
    fixed_field_error = check_fixed_field_subtraction()
    print("Three full 12x12 temporal inverses, periodic jumps, and all curvature-divergence terms passed.")
    print(f"Half-period angular mean is within {error} of {mean}. Lower bound 27/112.")
    print("Zero-mean gauge potential gives pole residue with angular leading term 13/4 and lower bound 3.")
    print(f"Noncommuting momentum shift gives cubic {cubic} and quartic coefficient {quartic_coefficient}.")
    print("Five reciprocal-momentum weights kill the entire cubic and retain 24 times the quartic coefficient.")
    print("Three noncommuting site products, including a singular site matrix, and two full inverse reconstructions.")
    print(f"Unequal Fourier tests at fixed curvature source have leading subtraction error {fixed_field_error}/Lambda^4.")
