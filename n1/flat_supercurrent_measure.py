"""Exact checks for the two signs of the separated regular-flat insertion."""

from itertools import combinations, permutations, product
from pathlib import Path
from runpy import run_path

from sympy import (
    I, Catalan, Matrix, Rational, diff, exp, eye, factor, gamma as gamma_function, integrate,
    kronecker_product, oo, pi, simplify, sin, sqrt, symbols, zeros,
)


def check_charged_schur(gamma, slash):
    """Eliminate the eight charged spinors directly in a real Pauli frame."""
    axes = [eye(3)[:, i] for i in range(3)]
    color = [Matrix.hstack(*(axis.cross(v) for v in axes)) for axis in axes]
    neutral = kronecker_product(axes[2], eye(4))
    charged = eye(12)[:, :8]
    x = Matrix([2, -1, 3, 5])
    y = Matrix([-3, 4, 2, 1])
    p = Matrix([1, 3, -2, 4])
    flat = kronecker_product(color[2], slash(p))
    variation = (kronecker_product(color[0], slash(x))
                 + kronecker_product(color[1], slash(y)))
    coupling = charged.H * variation * neutral
    schur = (coupling.H * (charged.H * flat * charged).inv() * coupling).applyfunc(simplify)
    charged_column = (x + I*y) / sqrt(2)
    paired = (slash(charged_column.conjugate()) * slash(p) * slash(charged_column)
              - slash(charged_column) * slash(p) * slash(charged_column.conjugate()))
    paired = (-I * paired / p.dot(p)).applyfunc(simplify)
    assert schur == paired

    three_form = zeros(4)
    columns = Matrix.hstack(x, p, y)
    for i, j, k in combinations(range(4), 3):
        three_form += columns[[i, j, k], :].det() * gamma[i]*gamma[j]*gamma[k]
    assert schur == 2 * three_form / p.dot(p)
    assert schur.H == -schur
    chirality = gamma[0]*gamma[1]*gamma[2]*gamma[3]
    dual = Matrix([simplify((g * chirality * schur).trace()/4) for g in gamma])
    assert (schur - chirality * slash(dual)).applyfunc(simplify) == zeros(4)
    assert dual.dot(p) == 0
    assert (schur.H * schur).applyfunc(simplify) == dual.dot(dual) * eye(4)
    u = Matrix([0, 1, -5, 2])
    for sign in (-1, 1):
        projection = (eye(4) + sign*chirality)/2
        assert simplify((projection * slash(u) * schur).trace()/2 + sign*u.dot(dual)) == 0


def check_gaussian_and_haar_factors():
    """Compute the Gaussian determinant, Wick covariance, and Haar prefactor."""
    v = Matrix(symbols("v1:4", real=True))
    axes = [eye(3)[:, j] for j in range(3)]
    skew = Matrix.hstack(*(v.cross(axis) for axis in axes))
    assert factor((eye(3) + skew.T*skew).det() - (1+v.dot(v))**2) == 0
    # Wick's rule for two independent standard Gaussians sends each
    # pair of coordinates to the Euclidean metric in the corresponding copy.
    covariance = zeros(3)
    for first, second in product(axes, repeat=2):
        component = first.cross(second)
        covariance += component * component.T
    assert covariance == 2*eye(3)
    r, angle = symbols("r angle", real=True)
    assert (4*pi * integrate(r**4, (r, 0, 1))
            * integrate(sin(angle)**3, (angle, 0, pi))) == 16*pi/15
    mean_abs = 2*integrate(r*exp(-r**2/2)/sqrt(2*pi), (r, 0, oo))
    assert simplify(mean_abs**2/2 - 1/pi) == 0
    frequency = symbols("frequency", positive=True)
    assert simplify(integrate(exp(-r)*sin(frequency*r)/frequency, (r, 0, oo))
                    - 1/(1+frequency**2)) == 0
    assert simplify(integrate(r**Rational(7, 3)*exp(-r), (r, 0, oo))
                    - gamma_function(Rational(10, 3))) == 0

    n, ell = symbols("N ell", positive=True)
    volume = n**4
    # Cancel the common (2*pi)^(d/2), P_N(0) and link-volume factors
    # in the regular numerator and the sixteen central contributions.
    haar = (2*pi)**3 * 16*pi**2 * sqrt(volume)/(8*pi)
    central = 512*sqrt(2)*pi**Rational(13, 2)
    assert simplify(haar / central * (ell/n)/n / pi
                    - ell/(32*sqrt(2)*pi**Rational(7, 2))) == 0


def check_neutral_covariance():
    """Check the missing constant harmonic and the two independent rows."""
    # A one-dimensional periodic derivative embedded on the first torus
    # axis. The other three components of the Maxwell Hessian are scalar.
    n = 8
    difference = zeros(n)
    for j in range(n):
        difference[j, j] = -1
        difference[j, (j+1) % n] = 1
    constant = Matrix.ones(n)/n  # orthogonal projector onto constants
    inverse = (difference.T*difference + constant).inv() - constant
    curvature = difference*inverse*difference.T
    assert curvature == eye(n)-constant
    profile = Matrix([1, -2, 1, 0, 0, 0, 0, 0])
    spectator = Matrix([0, 0, 0, 0, 1, 2, 0, 0])
    assert (profile.T*curvature*spectator)[0] == 0
    assert (profile.T*curvature*profile)[0] == profile.dot(profile)
    assert (spectator.T*curvature*spectator)[0] == spectator.dot(spectator) - Rational(9, n)


def check_flat_complement(gamma):
    """Test the two shifted projections and the squared-operator Rayleigh test."""
    radius = 4
    phase = 5
    # Units in which the reciprocal spacing is one. The three colors may
    # have distinct flat holonomy shifts even at a common integer momentum.
    for shift in (0, Rational(1, 3), -Rational(1, 3)):
        positive = {j for j in range(-15, 16) if abs(j + shift + phase) <= radius}
        negative = {j for j in range(-15, 16) if abs(j + shift - phase) <= radius}
        assert positive.isdisjoint(negative)
    derivatives = Matrix([[3, -2, 1, 4], [-1, 5, 2, 3], [0, 0, 0, 0]])
    axes = [eye(3)[:, j] for j in range(3)]
    changed = sum((kronecker_product(derivatives[:, j], gamma[j])
                   for j in range(4)), zeros(12, 4))
    flat = kronecker_product(axes[2], I*phase*gamma[0])
    assert flat.H*changed == zeros(4)
    gram = (flat+changed).H*(flat+changed) - flat.H*flat
    assert gram.applyfunc(simplify) == (derivatives.T*derivatives).trace() * eye(4)


def check_axis_exchange_and_reduced_current(gamma):
    """Compare the reduced spin trace with the derivative of its Pfaffian."""
    chirality = gamma[0]*gamma[1]*gamma[2]*gamma[3]
    lift = I * chirality * (gamma[0] - gamma[1])/sqrt(2)
    target_axes = (1, 0, 2, 3)
    for j, target in enumerate(target_axes):
        assert (lift * gamma[j] * lift.H - gamma[target]).applyfunc(simplify) == zeros(4)
    assert (lift * chirality * lift.H + chirality).applyfunc(simplify) == zeros(4)

    even_degrees = [()] + list(combinations(range(4), 2)) + [tuple(range(4))]

    def even_action(order):
        action = zeros(8)
        for j, basis in enumerate(even_degrees):
            image = tuple(order[i] for i in basis)
            reversed_pairs = sum(first > second for first, second in combinations(image, 2))
            action[even_degrees.index(tuple(sorted(image))), j] = (-1)**reversed_pairs
        return action

    assert (eye(8) - even_action(target_axes)).rank() == 4
    spatial_average = sum((even_action(order + (3,)) for order in permutations(range(3))), zeros(8))/6
    assert spatial_average.rank() == 2 and spatial_average**2 == spatial_average

    axes = [eye(3)[:, i] for i in range(3)]

    def adjoint(vector):
        return Matrix.hstack(*(vector.cross(axis) for axis in axes))

    spatial = eye(4)[:, :3]
    with_time = eye(4)[:, [0, 1, 3]]
    for field in (spatial, with_time, Matrix([[2, 1, 0], [0, -1, 2], [1, 3, 2], [3, 2, 4]])):
        rows = [field.row(j).T for j in range(4)]
        direct = sum((kronecker_product(adjoint(row), g)
                      for row, g in zip(rows, gamma)), zeros(12))
        inverse = direct.inv()
        gram = field.T*field
        gram_inverse = gram.inv()
        minors = []
        for omitted_row in range(4):
            remaining_rows = field.copy()
            remaining_rows.row_del(omitted_row)
            minors.append((-1)**(omitted_row+1) * remaining_rows.det())
        oriented_minors = Matrix(minors)
        assert field.T*oriented_minors == zeros(3, 1)
        assert oriented_minors.dot(oriented_minors) == gram.det()
        projection = field*gram_inverse*field.T
        spectator = rows[0].cross(rows[1])
        for j, row in enumerate(rows):
            # The real spin trace is an antisymmetric endomorphism of color.
            traced = Matrix(3, 3, lambda k, l: simplify(
                (gamma[j]*inverse[4*k:4*k+4, 4*l:4*l+4]).trace().as_real_imag()[0]/4))
            assert traced == -adjoint(gram_inverse*row)/2
            assert -2*traced*spectator == rows[0]*projection[j, 1] - rows[1]*projection[j, 0]
            axial_trace = Matrix(3, 3, lambda k, l: simplify(
                (chirality*gamma[j]*inverse[4*k:4*k+4, 4*l:4*l+4]).trace().as_real_imag()[0]/4))
            assert axial_trace == -oriented_minors[j]*gram/(2*gram.det())
        assert gram*spectator == oriented_minors[3]*rows[2] - oriented_minors[2]*rows[3]
        if field == spatial:
            responses = [(gram_inverse * row).cross(spectator) for row in rows[:3]]
            assert sum(response.dot(response) for response in responses) == 2
        if field == with_time:
            assert oriented_minors == Matrix([0, 0, -1, 0]) and gram*spectator == axes[2]

    g, r, m = symbols("g r M", positive=True)
    low_density = g**6/r * (g**2*r) * g * (g/r)**2
    high_density = g**6/r * (g**4/r**2) * g**2/r
    annulus = integrate(low_density + high_density, (r, m*sqrt(g), oo))
    assert simplify(annulus/g**Rational(21, 2) - 1/m - 1/(3*m**3)) == 0


def check_closed_polarized_coefficient():
    """Independently integrate the reduced column and verify the elliptic recurrences."""
    t, a, k = symbols("t a k", positive=True)
    quarter = Rational(1, 4)
    gamma_ratio = integrate(a**(3*quarter)*exp(-a/2), (a, 0, oo)) / sqrt(2*pi)
    radial_moment = integrate(t**Rational(3, 2)/(1+t**2)**Rational(3, 2), (t, 0, oo))
    column = 3*2**(3*quarter)*gamma_function(quarter)/8
    assert simplify(gamma_ratio*radial_moment / column) == 1
    u = symbols("u", positive=True)
    first = (1-k**2*u)**Rational(-1, 2)
    second = sqrt(1-k**2*u)
    assert simplify(k*diff(second, k) - second + first) == 0
    total_derivative = 2*sqrt(u*(1-u))*diff(sqrt(u*(1-u))*first, u)
    assert simplify(second-(1-k**2)*first-k*(1-k**2)*diff(first, k)
                    - k**2*total_derivative) == 0
    # The integration-by-parts recurrences use E(1)=1 and the zero
    # boundary value of (1-k^2)K(k). The zeroth K integral is 2G.
    elliptic_e_zero = (1+2*Catalan)/2
    elliptic_k_two = elliptic_e_zero/2
    elliptic_e_two = (1+elliptic_k_two)/4
    coefficient = sqrt(2/pi)/4 * column * (4/pi)*elliptic_e_two
    expected = 3*gamma_function(quarter)*(5+2*Catalan)/(2**(23*quarter)*pi**Rational(3, 2))
    assert simplify(coefficient/expected) == 1


if __name__ == "__main__":
    clifford = run_path(str(Path(__file__).with_name("mixed_ward.py")))
    check_charged_schur(clifford["gamma"], clifford["slash"])
    check_gaussian_and_haar_factors()
    check_neutral_covariance()
    check_flat_complement(clifford["gamma"])
    check_axis_exchange_and_reduced_current(clifford["gamma"])
    check_closed_polarized_coefficient()
    print("Real charged Schur matrix and normalized chiral traces agree.")
    print("Gaussian determinant, 16*pi/15 window, Gamma(10/3) tail and Haar normalization agree.")
    print("Neutral zero harmonic and complementary flat Rayleigh test agree.")
    print("Axis exchange, both reduced spin traces and g^(3/2) after normalization agree.")
    print("Polarized coefficient: 3*Gamma(1/4)*(5+2*Catalan)/(2^(23/4)*pi^(3/2)).")
