"""Exact checks of the two-gluino Pfaffian, radial Haar force and site spectrum."""

from sympy import I, Matrix, Rational, Symbol, cosh, diag, diff, eye, factor
from sympy import kronecker_product, pi, simplify, sinh, sqrt, symbols, zeros
from sympy.physics.matrices import msigma


def deleted_pair(matrix, first, second):
    kept = [index for index in range(matrix.rows) if index not in (first, second)]
    return matrix.extract(kept, kept)


def pfaffian(matrix):
    if matrix.rows == 0:
        return 1
    return sum((-1)**(index + 1) * matrix[0, index]
               * pfaffian(deleted_pair(matrix, 0, index))
               for index in range(1, matrix.rows) if matrix[0, index] != 0)


def pfaffian_variation(matrix, variation):
    return sum((-1)**(i + j + 1) * variation[i, j]
               * pfaffian(deleted_pair(matrix, i, j))
               for i in range(matrix.rows) for j in range(i + 1, matrix.rows)
               if variation[i, j] != 0)


def bordered(matrix, first, second, contact):
    upper = matrix.row_join(first).row_join(second)
    lower = (-first.T).col_join(-second.T)
    return upper.col_join(lower.row_join(Matrix([[0, contact], [-contact, 0]])))


def check_source(mass, direction):
    plane = Matrix([[0, 1], [-1, 0]])
    charge = diag(plane, -plane)
    dirac_change = zeros(2).row_join(eye(2)).col_join((-eye(2)).row_join(zeros(2)))
    dirac = direction * dirac_change
    block_change = diag(1, 1, -1, -1) / 5
    block = diag(eye(2)/2, eye(2)/3) + direction * block_change
    fine = dirac + mass * eye(4) + 2 * block.T * block
    fine_change = dirac_change + 2 * (block_change.T * block + block.T * block_change)
    gap_inverse = fine.inv()
    inverse_change = -gap_inverse * fine_change * gap_inverse
    site = 2 * eye(4) - 4 * block * gap_inverse * block.T
    site_change = -4 * (block_change * gap_inverse * block.T
                        + block * inverse_change * block.T
                        + block * gap_inverse * block_change.T)
    first, third = eye(4)[:, 0], eye(4)[:, 2]
    u = first + direction * third
    v = third + 2 * direction * first
    u_change, v_change = third, 2 * first
    row = u.T * gap_inverse
    column = gap_inverse * v
    row_change = u_change.T * gap_inverse + u.T * inverse_change
    column_change = inverse_change * v + gap_inverse * v_change

    matrix = bordered(charge * site, 2 * (row * block.T).T, 2 * charge * block * column,
                      (row * v)[0])
    variation = bordered(charge * site_change, 2 * (row_change * block.T + row * block_change.T).T,
                         2 * charge * (block_change * column + block * column_change),
                         (row_change * v + row * v_change)[0])
    assert matrix.T == -matrix and variation.T == -variation
    gapped_weight = pfaffian(charge * fine) / pfaffian(charge)
    weight_change = pfaffian_variation(charge * fine, charge * fine_change) / pfaffian(charge)
    numerator = gapped_weight * pfaffian(matrix) / pfaffian(2 * charge)
    derivative = (weight_change * pfaffian(matrix)
                  + gapped_weight * pfaffian_variation(matrix, variation)) / pfaffian(2 * charge)

    # The fine unnormalized Green function is m I - slashD, even at the joint zero.
    assert numerator == (u.T * (mass * eye(4) - dirac) * v)[0]
    assert numerator == 3 * mass * direction - direction + 2 * direction**3
    assert derivative == 3 * mass - 1 + 6 * direction**2
    if mass == direction == 0:
        assert site == zeros(4) and pfaffian(matrix) == 0 and derivative == -1
    if mass and direction:
        assert weight_change * pfaffian(matrix) != 0


def check_radial_haar():
    t = Symbol("t", positive=True)
    gradient_squared = t * (1 - t/4)
    haar_density = sqrt(gradient_squared) / pi
    laplacian = 3 * (2-t) / 4
    assert factor(diff(gradient_squared * haar_density, t) / haar_density - laplacian) == 0

    source = -t + 2*t**3
    weight = 1 - t/4
    transition = 4*t - 1
    collar = 1 - 3*transition**2 + 2*transition**3
    flux = gradient_squared * haar_density * weight * source
    endpoints = []
    for cutoff, left, right in ((1, 0, Rational(1, 4)), (collar, Rational(1, 4), Rational(1, 2))):
        force = -diff(weight, t) * cutoff * source * gradient_squared
        contacts = weight * (diff(cutoff * source, t) * gradient_squared + cutoff * source * laplacian)
        primitive = cutoff * flux
        assert factor(diff(primitive, t) / haar_density - (contacts - force)) == 0
        endpoints.append(primitive.subs(t, right) - primitive.subs(t, left))
    assert sum(endpoints) == 0

    # Truncating the source at an interior level adds a delta to its weak derivative.
    level = Rational(3, 8)
    interior = endpoints[0] + (collar * flux).subs(t, level) - (collar * flux).subs(t, Rational(1, 4))
    jump = -(collar * flux).subs(t, level)
    assert jump > 0 and interior + jump == 0

    # Strict collar contribution on 5/16 <= t <= 7/16.
    left, right = Rational(5, 16), Rational(7, 16)
    assert factor(-diff(collar, t) - 24*transition*(1-transition)) == 0
    assert transition.subs(t, left) == Rational(1, 4)
    assert transition.subs(t, right) == Rational(3, 4)
    assert 24*Rational(1, 4)*Rational(3, 4) >= 4
    assert weight.subs(t, right) >= Rational(3, 4)
    assert left * weight.subs(t, right) >= Rational(1, 4)
    assert left * (1 - 2*right**2) >= Rational(1, 8)
    lower_integral = (right-left)*Rational(3, 4)*Rational(1, 2)*Rational(1, 4)*Rational(1, 8)*4
    assert lower_integral == Rational(3, 512)  # measured in units of 1/pi


def check_site_spectrum():
    pair = zeros(2).row_join(eye(2)).col_join((-eye(2)).row_join(zeros(2)))
    chirality = diag(1, 1, -1, -1)
    block = (3*eye(4)/5).row_join(4*eye(4)/5).row_join(zeros(4))
    block = block.col_join(zeros(4, 8).row_join(eye(4)))
    gamma5 = diag(chirality, chirality)
    assert block * block.T == eye(8)
    counts = set()
    for strength in (Rational(1, 1000), Rational(1, 20), Rational(1, 3)):
        dirac = diag(strength * pair, 3 * pair, Rational(2, 3) * pair)
        inverse = (dirac + 2 * block.T * block).inv()
        site = 2 * eye(8) - 4 * block * inverse * block.T
        hermitian = gamma5 * site
        assert hermitian.T == hermitian
        direct = dirac.inv()
        assert direct == inverse + 4 * inverse * block.T * hermitian.inv() * gamma5 * block * inverse
        assert site.inv() == eye(8)/2 + block * direct * block.T
        site_inverse_squares = (Rational(1, 4) + (Rational(9, 25)/strength + Rational(16, 75))**2,
                                Rational(1, 4) + Rational(9, 4))
        assert hermitian.inv()**2 == diag(*(value * eye(4) for value in site_inverse_squares))
        for cutoff in (Rational(1, 100), Rational(1, 10), Rational(1, 4), Rational(3, 4)):
            retained = 4 * sum(1 for value in site_inverse_squares if value * cutoff**2 >= 1)
            fine_cutoff = cutoff / (1 - cutoff/2)
            comparison = 4 * sum(1 for value in (strength, 3, Rational(2, 3)) if value <= fine_cutoff)
            assert retained <= comparison
            counts.add(retained)
    assert counts == {0, 4, 8}


def check_temporal_current():
    pauli = [msigma(axis) for axis in (1, 2, 3)]
    generators = [-I * value / 2 for value in pauli]
    gamma = [kronecker_product(pauli[1], value) for value in pauli]
    gamma.append(kronecker_product(pauli[0], eye(2)))

    def bracket(left, right):
        return left * right - right * left

    def component(matrix, color):
        return -2 * (generators[color] * matrix).trace()

    dirac = zeros(12)
    adjoint_generators = []
    curvature = []
    force = []
    for color in range(3):
        adjoint = Matrix(3, 3, lambda row, col: component(bracket(generators[color], generators[col]), row))
        adjoint_generators.append(adjoint)
        dirac += kronecker_product(adjoint, gamma[color])
        curvature_spin, force_spin = zeros(4), zeros(4)
        for first in range(3):
            for second in range(3):
                field = bracket(generators[first], generators[second])
                curvature_spin += component(field, color) * bracket(gamma[first], gamma[second]) / 4
                force_spin += component(bracket(generators[first], field), color) * gamma[second]
        curvature.append(curvature_spin)
        force.append(force_spin)
    curvature = Matrix.vstack(*curvature)
    force = Matrix.vstack(*force)
    spatial_volume = gamma[0] * gamma[1] * gamma[2]
    gamma5 = spatial_volume * gamma[3]
    assert force == dirac * curvature == 2 * curvature * spatial_volume
    assert curvature.H * curvature == 3 * eye(4)
    assert spatial_volume**2 == -eye(4) and spatial_volume * gamma[3] == -gamma[3] * spatial_volume

    amplitude = Rational(1, 7)
    for momentum in (0, Rational(1, 3), Rational(-1, 3), 2):
        full = I * momentum * kronecker_product(eye(3), gamma[3]) + amplitude * dirac
        response = amplitude**5 * force.H * full.inv() * curvature
        denominator = momentum**2 + 4 * amplitude**2
        expected = 6 * I * momentum * amplitude**5 * gamma5 - 12 * amplitude**6 * eye(4)
        assert (denominator * response - expected).applyfunc(simplify) == zeros(4)
        assert simplify(denominator * response.trace()/4 + 12 * amplitude**6) == 0

    mass, length, distance = symbols("m ell r", positive=True)
    kernel = cosh(mass * (length/2 - distance)) / (2 * mass * sinh(mass * length/2))
    slope = diff(kernel, distance)
    assert simplify(diff(slope, distance) - mass**2 * kernel) == 0
    assert slope.subs(distance, length/2) == 0
    assert simplify(2 * slope.subs(distance, 0)) == -1

    # Doubling the third magnetic potential gives two visible spatial singular levels.
    anisotropic_dirac = dirac + kronecker_product(adjoint_generators[2], gamma[2])
    magnetic = Matrix.vstack(2 * curvature[:4, :], 2 * curvature[4:8, :], curvature[8:, :])
    square = anisotropic_dirac.H * anisotropic_dirac
    assert anisotropic_dirac.det() == 256
    z = Symbol("z")
    assert square.charpoly(z).as_expr() == ((z - 4)**4 * (z**2 - 8*z + 4)**4).expand()
    assert magnetic.H * magnetic == 9 * eye(4)
    assert magnetic.H * square * magnetic == 66 * eye(4)
    assert (square**2 - 8 * square + 4 * eye(12)) * magnetic == zeros(12, 4)
    for momentum in (0, Rational(2, 3), -2):
        full = I * momentum * kronecker_product(eye(3), gamma[3]) + anisotropic_dirac
        response = (anisotropic_dirac * magnetic).H * full.inv() * magnetic
        expected = -Rational(6) * (11 * momentum**2 + 6) / (momentum**4 + 8 * momentum**2 + 4)
        assert simplify(response.trace()/4 - expected) == 0


if __name__ == "__main__":
    for mass in (0, Rational(1, 5), Rational(2, 7)):
        for direction in (0, Rational(1, 4), Rational(-1, 3)):
            check_source(mass, direction)
    check_radial_haar()
    check_site_spectrum()
    check_temporal_current()
    print("Nine moving two-source Pfaffians and derivatives, including derivative -1 at corank four.")
    print("Radial Haar force, collar contribution at least 3/(512 pi), and nonzero spectral-cut jump.")
    print("Twelve site-count comparisons, with retained ranks 0, 4 and 8, and three exact inverse lifts.")
    print("Noncommuting SU(2) temporal current: four full 12x12 inverses, normalized trace -12 tau^6/(p^2+4 tau^2), Green jump -1.")
    print("Static magnetic potentials (1,1,2): two weighted levels, moments 9 and 66, and three inverse checks.")
