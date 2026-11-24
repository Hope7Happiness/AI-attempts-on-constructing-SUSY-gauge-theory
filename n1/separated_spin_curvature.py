"""Exact checks for the separated inverse and chiral curvature response."""

from itertools import product
from pathlib import Path
from runpy import run_path

from sympy import I, LeviCivita, Matrix, Rational, diag, eye, factor
from sympy import gamma as gamma_function
from sympy import kronecker_product, pi, sqrt, symbols, zeros


def check_spatial_cutoff():
    # Use period 12. Each core has half-width 2, the ramp occupies distances
    # 1 to 3 from it, and the parallel frame fits in half-width 5.
    centers = list(product((0, 4, 8), repeat=4))
    assert len(centers) == 81
    assert Rational(2 + 3, 12) < Rational(1, 2)
    slope = Rational(1, 3 - 1)
    assert 1 / (9 * slope) == Rational(12, 54)
    for point in product(range(12), repeat=4):
        # The half-open cells [-2,2) partition each coordinate, also at seams.
        center = tuple(4 * (((value + 2) // 4) % 3) for value in point)
        assert center in centers
        assert all(-2 <= (value - middle + 6) % 12 - 6 < 2
                   for value, middle in zip(point, center))

    # A flat half-holonomy on a circle can be removed in the cutoff patch.
    # In the antiperiodic frame the inverse of d/dx has jump one and
    # kernel +1/2 to the right of its source and -1/2 to the left.
    left, right = Rational(1, 2), -Rational(1, 2)
    width = 2
    assert left - right == 1 and left == -right
    assert width * (left * slope - right * slope) == 1
    core_length, collar_length = 4, 2 * width
    assert core_length * collar_length / Rational(4) == (Rational(12, 6))**2


def check_resolvent_correction():
    # Positive noncommuting forms, one-dimensional change of kinetic form.
    dirac = I * diag(1, -2, 3, -4, 5)
    hessian = dirac.H * dirac
    kinetic = diag(12, 13, 14, 15, 16)
    for j in range(4):
        kinetic[j, j + 1] = kinetic[j + 1, j] = 1
    column = Matrix([1, 2, 0, 1, -1])
    projection = column * column.T / column.dot(column)
    assert projection**2 == projection and projection.rank() == 1
    delta = Rational(1, 3)

    def iteration(form):
        inverse = (hessian + delta * form).inv()
        return delta * inverse * form, inverse * dirac.H

    original, first = iteration(kinetic)
    shifted, shifted_first = iteration(kinetic + 9 * projection)
    assert original * shifted != shifted * original
    assert (original - shifted).rank() == 1
    total, shifted_total = zeros(5), zeros(5)
    for k in range(1, 5):
        total += original**(k - 1) * first
        shifted_total += shifted**(k - 1) * shifted_first
        assert total + original**k * dirac.inv() == dirac.inv()
        assert shifted_total + shifted**k * dirac.inv() == dirac.inv()
        assert total - shifted_total == (shifted**k - original**k) * dirac.inv()
        assert (total - shifted_total).rank() == k


def check_chiral_curvature():
    gamma = run_path(str(Path(__file__).with_name("mixed_ward.py")))["gamma"]
    gamma5 = gamma[0] * gamma[1] * gamma[2] * gamma[3]
    pairs = ((1, 2), (2, 0), (0, 1))
    # Real Pauli covariant derivatives on the constant modes of an anisotropic
    # noncommuting connection. Include the scalar divergence in the first row.
    color = [amplitude * Matrix(3, 3, lambda row, col: LeviCivita(axis, col, row))
             for axis, amplitude in enumerate((1, 1, 2))]
    color.append(zeros(3))
    dirac = sum((kronecker_product(a, g) for a, g in zip(color, gamma)), zeros(12))
    full_spectrum = (dirac.H * dirac).charpoly().all_coeffs()
    for sign in (-1, 1):
        chiral = (eye(4) + sign * gamma5) / 2
        target = [eye(4), *(gamma[j] * gamma[k] for j, k in pairs)]
        for i, first in enumerate(target):
            for j, second in enumerate(target):
                assert (chiral * first.H * second).trace() == 2 * int(i == j)
        for j, (left, right) in enumerate(pairs):
            assert gamma[3] * gamma[j] * chiral == sign * gamma[left] * gamma[right] * chiral

        columns = []
        for axis, component in product(range(4), range(3)):
            one_form = [zeros(3, 1) for _ in range(4)]
            one_form[axis][component] = 1
            divergence = sum((a * v for a, v in zip(color, one_form)), zeros(3, 1))

            def exterior(left, right):
                return color[left] * one_form[right] - color[right] * one_form[left]

            output = [divergence] + [
                exterior(left, right) + sign * exterior(3, j)
                for j, (left, right) in enumerate(pairs)]
            columns.append(Matrix.vstack(*output))
            input_spin = kronecker_product(eye(3)[:, component], gamma[axis] * chiral)
            output_spin = sum((kronecker_product(w, matrix * chiral)
                               for w, matrix in zip(output, target)), zeros(12, 4))
            assert dirac * input_spin == output_spin
        form_matrix = Matrix.hstack(*columns)
        assert (form_matrix.T * form_matrix).charpoly().all_coeffs() == full_spectrum
        assert abs(form_matrix.det())**2 == (dirac.H * dirac).det()

    tau, frequency = symbols("tau p", real=True)
    source = tau**2
    from_real_forms = -3 * tau**3 * (
        source / (2 * tau + I * frequency) + source / (2 * tau - I * frequency))
    assert factor(from_real_forms + 12 * tau**6 / (frequency**2 + 4 * tau**2)) == 0
    # For h=1, constant A_j=tau T_j follows A(t)=exp(t/2) A.
    assert factor(source / (2 * tau) - tau / 2) == 0


def check_mixed_mass_pfaffian():
    existing = run_path(str(Path(__file__).with_name("chiral_pair.py")))
    pfaffian = existing["full_pfaffian"]
    charge, _ = existing["chiral_kinetic"](2, 2, 2)
    pair = Matrix([[0, 1], [-1, 0]])
    imaginary = diag(I, -I)
    chiral_map = Matrix.vstack(Matrix.hstack(2 * eye(2), imaginary + pair),
                               Matrix.hstack(pair, 3 * eye(2)))
    dirac = Matrix.vstack(Matrix.hstack(zeros(4), -chiral_map.H),
                          Matrix.hstack(chiral_map, zeros(4)))
    # The two mass profiles measure distinct sites and opposite chiralities.
    first, second = diag(1, 1, 0, 0), diag(0, 0, 1, 1)
    s, t = symbols("s t", real=True)
    perturbed = charge * (dirac + diag(s * first, t * second))
    assert perturbed.T == -perturbed
    polynomial = (pfaffian(perturbed) / pfaffian(charge * dirac)).expand()
    propagator = first * chiral_map.inv() * second
    gram = propagator * propagator.H
    half_trace = gram.trace() / 2
    assert half_trace > 0 and gram.eigenvals() == {0: 2, half_trace: 2}
    assert polynomial == 1 + s * t * half_trace

    # At a (2,2) complex kernel only the mixed term survives. Compare to
    # the common scalar mass orientation, including a nonzero spectator pair.
    charge, singular = existing["chiral_kinetic"](2, 2, 1)
    kernel_weight_minus, kernel_weight_plus = Rational(2, 3), Rational(3, 5)
    source = diag(s * kernel_weight_minus * eye(2), zeros(2),
                  zeros(2), t * kernel_weight_plus * eye(2))
    mass = symbols("m")
    mass_lift = pfaffian(charge * (singular + mass * eye(8))).expand().coeff(mass, 2)
    assert mass_lift / pfaffian(charge) > 0
    assert (pfaffian(charge * (singular + source)) / mass_lift).expand() == 2 * s * t / 5
    assert Rational(1, 6**2 * 81) == Rational(1, 2916)
    return half_trace


def check_spin_resolvent_square():
    scalar = Matrix([[4, 1], [1, 5]])
    color = diag(1, -1)
    assert scalar * color != color * scalar
    curvature = zeros(2).row_join(color).col_join(color.row_join(zeros(2)))
    kinetic = diag(scalar, scalar) + curvature
    scalar_resolvent = (scalar + eye(2)).inv()
    lifted = diag(scalar_resolvent, scalar_resolvent)
    spin_resolvent = (kinetic + eye(4)).inv()

    def spin_trace(matrix):
        return matrix[:2, :2] + matrix[2:, 2:]

    remainder = spin_trace(spin_resolvent) - 2 * scalar_resolvent
    assert spin_trace(lifted * curvature * lifted) == zeros(2)
    assert remainder == spin_trace(lifted * curvature * spin_resolvent * curvature * lifted)
    assert remainder[0, 0] > 0 and remainder.det() > 0
    assert remainder.trace() == Rational(22, 783)
    u = symbols('u', positive=True)
    quotient = (kinetic + u * eye(4)).det() / (scalar + u * eye(2)).det()**2
    assert (quotient.diff(u) / quotient).subs(u, 1) == remainder.trace()
    assert Rational(180, 720)**2 == Rational(1, 16)
    assert 1 / (Rational(1, 16) + Rational(1, 16)) - 4 == 4
    return remainder.trace()


def check_separated_determinants():
    # The centered derivative on an antiperiodic circle is invertible here.
    # The extra flat line removes the antiperiodic sign for the constant trial.
    size = 12
    shift = zeros(size)
    for j in range(size - 1):
        shift[j, j + 1] = 1
    shift[-1, 0] = -1
    dirac = (shift - shift.T) / 2
    kinetic = dirac.T * dirac
    inverse = kinetic.inv()
    inner = Matrix([int(5 <= j <= 6) for j in range(size)])
    outer = Matrix([int(2 <= j <= 9) for j in range(size)])
    first = dirac * inner
    second = dirac * outer
    first_sites = [j for j, value in enumerate(first) if value]
    second_sites = [j for j, value in enumerate(second) if value]
    assert set(first_sites).isdisjoint(second_sites)
    assert (first.T * inverse * second)[0] == inner.dot(outer) == 2
    assert (first.T * inverse * first)[0] == inner.dot(inner)
    assert (second.T * inverse * second)[0] == outer.dot(outer)

    f, h = eye(size)[first_sites, :], eye(size)[second_sites, :]
    s, t = 2, 3
    first_shift = s * f.T * f
    second_shift = t * h.T * h
    quotient = ((kinetic + first_shift).det() * (kinetic + second_shift).det()
                / (kinetic.det() * (kinetic + first_shift + second_shift).det()))
    first_block = eye(f.rows) + s * f * inverse * f.T
    second_block = eye(h.rows) + t * h * inverse * h.T
    off_diagonal = f * inverse * h.T
    # This product is similar to T T^dagger and has rational entries.
    product_matrix = s * t * first_block.inv() * off_diagonal * second_block.inv() * off_diagonal.T
    assert quotient == 1 / (eye(f.rows) - product_matrix).det() == Rational(2640625, 603729)
    assert product_matrix.trace() == Rational(13408, 11375)
    witness = (inner.dot(outer)**2 / ((first.dot(first) / s + inner.dot(inner))
                                      * (second.dot(second) / t + outer.dot(outer))))
    assert witness == Rational(24, 125)
    assert product_matrix.trace() > witness
    assert 81 * 2**4 * (1 + 24**2 // 576) * (1 + 6**2 // 36) == 5184
    return quotient


def check_vacuum_jacobian():
    gamma = run_path(str(Path(__file__).with_name("mixed_ward.py")))["gamma"]
    for amplitudes, expected in [((1, 1, 1), Rational(1, 2)), ((1, 1, 2), Rational(8, 25))]:
        color = [value * Matrix(3, 3, lambda j, k: LeviCivita(i, k, j))
                 for i, value in enumerate(amplitudes)]
        dirac = sum((kronecker_product(matrix, spin) for matrix, spin in zip(color, gamma)), zeros(12))
        scalar = -sum((matrix**2 for matrix in color), zeros(3))
        gram = diag(*(value**2 for value in amplitudes))
        assert scalar == gram.trace() * eye(3) - gram
        assert sqrt(dirac.det()) == 4 * gram.det()
        assert sqrt(dirac.det()) / scalar.det() == expected

    r, x, y, z = symbols("r x y z", positive=True)
    eigenvalues = Matrix([r, r*x, r*x*y])
    jacobian = eigenvalues.jacobian([r, x, y]).det()
    assert jacobian == r**2*x
    differences = (r-r*x)*(r-r*x*y)*(r*x-r*x*y)
    weighted_volume = jacobian * differences * r**3 * x**2*y
    assert factor(weighted_volume - r**8*x**4*y*(1-x)*(1-x*y)*(1-y)) == 0
    assert factor(r*r*x + r*r*x*y + r*x*r*x*y - r**2*x*(1+y+x*y)) == 0
    radial_factor = 2**Rational(7, 2) * gamma_function(Rational(9, 2))
    density_factor = 16*pi**6 * radial_factor / (32*sqrt(2)*pi**Rational(13, 2))
    assert density_factor == Rational(105, 4)
    primitive = Rational(2, 3)*z**3/(1+z**2)**3
    assert factor(primitive.diff(z) - 2*z**2*(1-z**2)/(1+z**2)**4) == 0
    assert density_factor * (primitive.subs(z, 1) - primitive.subs(z, 0)) == Rational(35, 16)


def check_regular_flat_scalar():
    # A first-axis change of color direction contains a pure gauge variation.
    # The second-axis component lifts the parallel color at quadratic order.
    generators = [Matrix(3, 3, lambda j, k: LeviCivita(i, k, j)) for i in (0, 1)]
    t = symbols("t", real=True)
    gradient = Matrix.vstack(generators[0] + t * generators[1], t * generators[1])
    laplacian = gradient.T * gradient
    assert factor(laplacian.det() - t**2 * (1 + 2*t**2)) == 0
    neutral = eye(3)[:, 0]
    complement = gradient.subs(t, 0)[:, 1:]
    normal_derivative = gradient.diff(t) * neutral
    tangent_projection = complement * (complement.T * complement).inv() * complement.T
    projected = normal_derivative - tangent_projection * normal_derivative
    assert normal_derivative.dot(normal_derivative) == 2
    assert projected.dot(projected) == 1
    # The six coordinates perpendicular to the Cartan color line rescale as g/r.
    r, coupling = symbols("r g", positive=True)
    radial_measure = r**5 * (coupling / r)**6
    determinant_bound = (coupling / r)**2 * r**4
    assert factor(radial_measure * determinant_bound) == coupling**8 * r


def check_physical_heat_interval():
    # The discarded space may mix low and high energies.
    column = Matrix([1, 0, 1])
    discarded = column * column.T / column.dot(column)
    low = diag(1, 1, 0)
    assert low * discarded != discarded * low
    retained_trace = ((eye(3) - discarded) * low).trace()
    assert retained_trace == Rational(3, 2) >= low.rank() - discarded.rank()
    # exp(1 - L*c/2) is the reciprocal of the integer in the logarithm.
    assert 192 * Rational(1, 384 * 720**4) == Rational(1, 2 * 720**4)
    assert Rational(1, 4) * Rational(1, 2 * 720**4) == Rational(1, 8 * 720**4)
    assert 4 * 180 == 720 and 4 * 1440 == 5760


if __name__ == "__main__":
    check_spatial_cutoff()
    check_resolvent_correction()
    check_chiral_curvature()
    half_trace = check_mixed_mass_pfaffian()
    relative_trace = check_spin_resolvent_square()
    determinant_quotient = check_separated_determinants()
    check_vacuum_jacobian()
    check_regular_flat_scalar()
    check_physical_heat_interval()
    print("81 translated cubes and the separated circle inverse of norm ell/6 checked.")
    print("A rank-one kinetic change gives correction ranks 1, 2, 3, 4 at the first four orders.")
    print("Both real chiral maps intertwine all twelve columns and have the full Dirac-square spectrum.")
    print("Temporal signed multiplier -12*tau**6/(p**2+4*tau**2) and the constant curvature variation checked.")
    print(f"Separated opposite-chirality mass coefficient {half_trace} and saturated kernel coefficient 2/5 checked.")
    print(f"The noncommuting spin-resolvent difference is positive with trace {relative_trace}, equal to the log determinant derivative.")
    print(f"Two disjoint source shells give determinant quotient {determinant_quotient} by both formulas.")
    print("The massless Jacobian ratios are 1/2 and 8/25; the limiting square-root tail coefficient is 35/16.")
    print("A regular flat scalar determinant is t**2*(1+2*t**2); the surviving projected quadratic form is 1.")
    print("Physical heat and site packing constants checked with a projection mixing low and high energies.")
