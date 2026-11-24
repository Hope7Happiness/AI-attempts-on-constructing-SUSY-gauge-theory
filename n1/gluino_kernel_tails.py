"""Exact quartet unfolding, Majorana tail and chiral source checks."""

from sympy import I, Matrix, Rational, Symbol, conjugate, cos, diag, eye, factor, integrate
from sympy import kronecker_product, limit, oo, pi, simplify, sin, sqrt, symbols, zeros
from sympy.physics.matrices import msigma


def clifford_frame():
    x, y, z = (msigma(j) for j in (1, 2, 3))
    gamma = (kronecker_product(x, eye(2)), kronecker_product(y, eye(2)),
             kronecker_product(z, x), kronecker_product(z, y))
    real_structure = gamma[1] * gamma[3]
    assert real_structure * real_structure.conjugate() == -eye(4)
    assert all(real_structure * g.conjugate() == g * real_structure for g in gamma)
    triples = tuple(gamma[i] * gamma[j] * gamma[k]
                    for i, j, k in ((0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 1, 2)))
    for i, left in enumerate(triples):
        assert left.H == -left
        for j, right in enumerate(triples):
            assert left * right + right * left == -2 * (i == j) * eye(4)
    return gamma, triples


def check_four_modes():
    gamma, triples = clifford_frame()
    # alpha=1, k=2. The fourth momentum has both temporal and spatial components.
    momenta = ((0, 0, 0, 1), (0, 0, 0, 3), (0, 0, 0, 5), (2, 0, 0, 1))
    pairs = ((0, 1), (1, 2), (2, 0), (1, 2))
    parameters = symbols("y1:5", real=True)
    lower_columns, charged_blocks = [], []
    for momentum, (i, j), y in zip(momenta, pairs, parameters):
        clifford_p = sum((n * g for n, g in zip(momentum, gamma)), zeros(4))
        charged_blocks.extend((I * clifford_p, -I * clifford_p))
        lower_columns.extend((-I * (gamma[i] + I * y * gamma[j]) / sqrt(2),
                              I * (gamma[i] - I * y * gamma[j]) / sqrt(2)))

    charged = diag(*charged_blocks)
    inverse = diag(*(block.inv() for block in charged_blocks))
    column = Matrix.vstack(*lower_columns)
    schur = (column.H * inverse * column).applyfunc(simplify)
    coordinates = Matrix([simplify((triple.H * schur).trace() / 4) for triple in triples])
    expansion = sum((x * t for x, t in zip(coordinates, triples)), zeros(4))
    assert (expansion - schur).applyfunc(simplify) == zeros(4)
    jacobian = coordinates.jacobian(parameters)
    assert jacobian == Matrix([[-2, 0, 0, 0], [0, -Rational(2, 3), 0, -Rational(2, 5)],
                               [0, 0, -Rational(2, 5), 0], [0, 0, 0, -Rational(4, 5)]])
    assert jacobian.det() == Rational(32, 75)
    z = Rational(1, 7)
    for values in ((0, 0, 0, 0), (1, -2, Rational(1, 3), 2)):
        point = dict(zip(parameters, values))
        coupling = z * column.subs(point)
        full = zeros(4).row_join(-coupling.H).col_join(coupling.row_join(charged))
        lifted = eye(4).col_join(-inverse * coupling)
        effective = (z**2 * schur.subs(point)).applyfunc(simplify)
        assert (full * lifted - effective.col_join(zeros(32, 4))).applyfunc(simplify) == zeros(36, 4)
        if effective == zeros(4):
            assert lifted.rank() == 4 and charged.det() != 0
        else:
            reconstructed = diag(zeros(4), inverse) + lifted * effective.inv() * lifted.H
            assert (full * reconstructed).applyfunc(simplify) == eye(36)

    spin = Matrix(2, 2, lambda i, j: (gamma[i] * triples[0] * gamma[3] * gamma[j]).trace() / 4)
    assert spin == Matrix([[0, 1], [-1, 0]])
    t, s = symbols("t s", real=True)
    force = Matrix([-cos(t), -sin(t)])
    spectator = Matrix([-sin(s), cos(s)])
    assert simplify((force.T * spin * spectator)[0] + cos(t - s)) == 0

    coordinates = symbols("x1:5", real=True)
    kappa = Symbol("kappa", positive=True)
    effective = sum((x * t for x, t in zip(coordinates, triples)), zeros(4))
    radius_squared = sum(x**2 for x in coordinates)
    assert (effective**2 + radius_squared * eye(4)).applyfunc(simplify) == zeros(4)
    assert factor((effective + kappa * eye(4)).det() - (kappa**2 + radius_squared)**2) == 0


def check_tails():
    theta = Symbol("theta", real=True)
    hemisphere = [simplify(4 * pi * integrate(cos(theta)**power * sin(theta)**2,
                                              (theta, 0, pi / 2))) for power in (6, 8)]
    assert hemisphere == [5 * pi**2 / 64, 7 * pi**2 / 128]
    weighted_area, next_area = hemisphere
    threshold = Symbol("T", positive=True)
    offset, gradient = Rational(2, 5), Rational(1, 3)
    tails = []
    for sign in (1, -1):
        scale = threshold - sign * offset
        # I=x_1/|x|^2+offset, with Haar-Pfaffian density |x|^2(1+gradient*x_1).
        tail = weighted_area / (6 * scale**6) + sign * gradient * next_area / (7 * scale**7)
        tails.append(tail)
        assert limit(threshold**6 * tail, threshold, oo) == 5 * pi**2 / 384
    difference = limit(threshold**7 * (tails[0] - tails[1]), threshold, oo)
    assert difference == 2 * offset * weighted_area + 2 * gradient * next_area / 7


def check_chiral_sources():
    symplectic = Matrix([[0, 1], [-1, 0]])

    def pair(vector):
        return vector.row_join(symplectic * vector.conjugate())

    source_u = pair(Matrix([1 - I, 2]))
    source_v = pair(Matrix([2 + I, 1 + 2 * I]))
    variation = source_v * source_u.H
    parameter = Symbol("t", real=True)
    partitions = []
    linear_integral = 0
    quadratic_integral = 0
    for alpha, beta, weight in ((1 + 2 * I, 2 - I, 2), (-2 + I, -1 + I, 3), (0, 0, 1)):
        chiral = Matrix([[alpha, beta], [-conjugate(beta), conjugate(alpha)]])
        polynomial = ((chiral + parameter * variation).det()).expand()
        partitions.append(weight * polynomial)
        if chiral.det():
            compression = (source_u.H * chiral.inv() * source_v).applyfunc(simplify)
            a, b = compression[0, 0], compression[0, 1]
            assert compression == Matrix([[a, b], [-b.conjugate(), a.conjugate()]])
            assert simplify(polynomial - chiral.det() * (
                1 + parameter * (a + a.conjugate()) + parameter**2 * (abs(a)**2 + abs(b)**2))) == 0
            linear_integral += weight * chiral.det() * (a + a.conjugate()) / 2
            quadratic_integral += weight * chiral.det() * (abs(a)**2 + abs(b)**2)
        else:
            assert polynomial == parameter**2 * variation.det() and variation.det() > 0
    partition = sum(partitions)
    assert simplify(partition.coeff(parameter, 1) - 2 * linear_integral) == 0
    assert simplify(partition.coeff(parameter, 2) - quadratic_integral) == variation.det()
    assert simplify((partition - partition.subs(parameter, -parameter)) / (4 * parameter)
                    - linear_integral) == 0


def check_weighted_inverse_through_a_zero():
    def quaternion(alpha, beta):
        return Matrix([[alpha, beta], [-conjugate(beta), conjugate(alpha)]])

    mixing = quaternion(-1 + 2 * I, 1 - I)
    triangular = eye(2).row_join(mixing).col_join(zeros(2).row_join(eye(2)))
    regular_block = quaternion(2 + I, -1)
    parameter = Symbol("x", real=True)
    vanishing_block = parameter * quaternion(1 - I, 2 + I)
    chiral = triangular * diag(regular_block, vanishing_block) * triangular.H
    determinant = factor(chiral.det())
    assert determinant == 42 * parameter**2
    adjugate = chiral.adjugate().applyfunc(factor)
    assert adjugate.subs(parameter, 0) == zeros(4)
    assert adjugate.diff(parameter).subs(parameter, 0).rank() == 2
    assert chiral.subs(parameter, 0).rank() == 2
    assert chiral.subs(parameter, 0).adjugate() == zeros(4)

    weighted = zeros(4).row_join(adjugate).col_join((-adjugate.H).row_join(zeros(4)))
    for x in (Rational(-1, 2), Rational(2, 3)):
        lower = chiral.subs(parameter, x)
        schur = zeros(4).row_join(-lower.H).col_join(lower.row_join(zeros(4)))
        assert (weighted.subs(parameter, x) - determinant.subs(parameter, x) *
                schur.inv()).applyfunc(simplify) == zeros(8)


def check_massive_source_and_spectral_product():
    symplectic = Matrix([[0, 1], [-1, 0]])
    u, v = Matrix([1 - I, 2]), Matrix([2 + I, 1 + 2 * I])
    source_u = u.row_join(symplectic * u.conjugate())
    source_v = v.row_join(symplectic * v.conjugate())
    delta = source_v * source_u.H
    mass = Rational(3, 5)
    for chiral in (Matrix([[1 + I, 2], [-2, 1 - I]]), zeros(2)):
        massive = (mass * eye(2)).row_join(-chiral.H).col_join(chiral.row_join(mass * eye(2)))
        inverse = massive.inv()
        compression = (source_u.H * inverse[:2, 2:] * source_v).applyfunc(simplify)
        a, b = compression[0, 0], compression[0, 1]
        alpha = simplify((u.H * inverse[:2, :2] * u)[0])
        beta = simplify((v.H * inverse[2:, 2:] * v)[0])
        assert alpha > 0 and beta > 0
        for t in (Rational(-2, 3), Rational(1, 4)):
            shifted = chiral + t * delta
            full = (mass * eye(2)).row_join(-shifted.H).col_join(shifted.row_join(mass * eye(2)))
            ratio = (abs(1 + t * a)**2 + t**2 * (abs(b)**2 + alpha * beta)).expand()
            assert ratio > 0 and simplify(full.det() / massive.det() - ratio**2) == 0

    # One quaternionic diagonal change crosses the hard cutoff in both directions.
    cutoff = Rational(1, 2)

    def mass_factor(s):
        return s**2 / (s**2 + mass**2)

    def low_factor(s):
        return mass_factor(s) if s < cutoff else 1

    for before, after in ((Rational(1, 4), 2), (3, cutoff), (cutoff, Rational(1, 3))):
        correction = mass_factor(after) * low_factor(before) / (mass_factor(before) * low_factor(after))
        upper = (1 + mass**2 / cutoff**2)**2
        assert 1 / upper <= correction <= upper

    # A rectangular chiral block has four index-protected zero modes.
    # At two opposite sources its Majorana weights give a nonzero m^2 insertion.
    for t in (1, -1):
        chiral = ((2 + t) * eye(2)).col_join(t * eye(2)).col_join(zeros(2))
        full = (mass * eye(2)).row_join(-chiral.H).col_join(chiral.row_join(mass * eye(6)))
        predicted = mass**2 * (mass**2 + (2 + t)**2 + t**2)
        assert full.det() == predicted**2
    assert (mass**2 * (mass**2 + 10) - mass**2 * (mass**2 + 2)) / 4 == 2 * mass**2


if __name__ == "__main__":
    check_four_modes()
    check_tails()
    check_chiral_sources()
    check_weighted_inverse_through_a_zero()
    check_massive_source_and_spectral_product()
    print("Four charged Fourier blocks give Schur Jacobian determinant 32/75.")
    print("Full 36-dimensional lift at a quartet and inverse off it. Electric spin trace is -cos(t-s).")
    print("Majorana lift ratio r^2/(r^2+kappa^2). Both signed tails have coefficient 5 pi^2/384.")
    print("Two chiral determinant updates and an exactly saturated zero give the signed partition difference.")
    print("An eight-dimensional mixed Schur block has weight 42 x^2 and a regular weighted inverse through x=0.")
    print("The positive-mass partition ratio includes alpha*beta at a quartet. Three hard-cutoff products obey interlacing.")
    print("Four protected zero modes give signed source 2 m^2 in the rectangular chiral test.")
