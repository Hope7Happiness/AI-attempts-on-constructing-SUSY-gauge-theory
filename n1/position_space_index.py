"""Exact checks for the spatial index and the physical site-mass contraction."""

from collections import Counter
from itertools import permutations, product

from sympy import (
    I, Matrix, Rational, chebyshevt, cos, diag, eye, factor, kronecker_product,
    limit, oo, pi, simplify, symbols, zeros,
)
from sympy.physics.matrices import msigma


def permutation_sign(order):
    inversions = sum(i > j for k, i in enumerate(order) for j in order[k+1:])
    return (-1)**inversions


def check_sphere_charge():
    # Auxiliary spin matrices in an oriented orthonormal tangent frame at the pole.
    gamma = [kronecker_product(msigma(1), msigma(j)) for j in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(2), eye(2)))
    fifth = gamma[0]*gamma[1]*gamma[2]*gamma[3]
    projector = (eye(4) - fifth)/2
    assert projector**2 == projector.H == projector and projector.rank() == 2
    tangent = [-matrix/2 for matrix in gamma]
    curvature_square = 0
    for order in permutations(range(4)):
        term = projector
        for j in order:
            term = term*tangent[j]
        curvature_square += permutation_sign(order)*term.trace()
    assert curvature_square == -3
    for left, right in permutations(tangent, 2):
        assert (projector*(left*right-right*left)).trace() == 0
    sphere_volume = 8*pi**2/3
    assert -curvature_square*sphere_volume/(8*pi**2) == 1
    lift = fifth*(gamma[0]-gamma[1])
    assert (lift.H*lift).expand() == 2*eye(4)
    for i, swapped in enumerate((1, 0, 2, 3)):
        assert (lift*gamma[i]*lift.H/2).expand() == gamma[swapped]
    assert (lift*fifth*lift.H/2).expand() == -fifth


def check_rank_and_graph():
    # A low chiral channel connects opposite sites; the other channel has D = 2.
    # Three direct copies give the dimension mismatch in the proof.
    k = 1024
    slope = Rational(k*k-1, 4*k)
    block = Matrix([[0, 0], [slope, 0]])
    green = zeros(2).row_join(block).col_join((-block.T).row_join(zeros(2)))
    site = (eye(4)/2+green).inv()
    positive = diag(1, 1, 0, 0)
    chirality = 2*positive-eye(4)
    inside = diag(1, 0, 1, 0)
    modified = (eye(4)-chirality*(eye(4)-site))/2
    twisted = inside
    assert site.T == chirality*site*chirality
    assert site+site.T == site.T*site and modified**2 == modified
    assert site*modified == positive*site
    assert 3*((inside*twisted).rank()-(inside*positive).rank()) == 3

    gap = Rational(4*k, k*k+1)
    singular = diag(2, gap, gap, 2)
    assert singular**2 == site.T*site
    polar = site*singular.inv()
    assert polar.T*polar == eye(4) and polar*modified == positive*polar
    tolerance = gap/2
    assert (modified-twisted)**2 == tolerance**2*diag(0, 1, 1, 0)
    assert (inside*site-site*inside).norm()**2 <= Rational(1, 32)**2
    kernel_vector = eye(4)[:, 2]
    zero = zeros(4, 1)
    assert inside*positive*polar*kernel_vector == zero
    assert (positive*polar*kernel_vector).norm()**2 == 1-tolerance**2

    vector = modified*kernel_vector
    horizontal = positive*vector
    assert inside*horizontal == zero and horizontal != zero
    assert vector == horizontal+2*green*horizontal
    assert inside*vector == 2*inside*green*(eye(4)-inside)*horizontal
    assert (inside*vector).norm() == 1-tolerance**2
    assert horizontal.norm() <= tolerance
    assert slope >= (1-tolerance**2)/(2*tolerance)
    return gap


def check_mass_transform():
    # s = 6/5 and sqrt(1-s^2/4)/s = 2/3 on the single mixing channel.
    green = Matrix([[0, Rational(2, 3)], [Rational(-2, 3), 0]])
    site = (eye(2)/2+green).inv()
    positive = diag(1, 0)
    negative = eye(2)-positive
    chirality = positive-negative
    hermitian = chirality*site
    assert hermitian.T == hermitian
    assert hermitian.inv()*chirality == eye(2)/2+green
    assert chirality*hermitian.inv() == eye(2)/2-green
    spectral = Rational(6, 5)
    assert site.T*site == spectral**2*eye(2)
    # Rational parametrization of (x/2)^2+1 and both Jacobian factors.
    z = symbols('z', real=True, positive=True)
    u = 4*z/(1-z**2)
    root = (1+z**2)/(1-z**2)
    mass = u/root
    assert factor(root**2-1-u**2/4) == 0
    assert factor(u.diff(z)/root**2 - mass.diff(z)*root) == 0
    massive = green*(eye(2)+mass*green).inv()
    integrand = positive*site*negative/(spectral**2+u**2)
    assert (integrand+positive*massive*negative/root**2).applyfunc(factor) == zeros(2)
    # d[2 asinh(u/2)]/dz = u'/root for 0 <= z < 1.
    assert factor(mass.diff(z)/(1-mass**2/4) - u.diff(z)/root) == 0


def check_massless_endpoint():
    # Tracing over the quaternionic double produces the Majorana factor of two.
    block = Matrix([[1, 0], [1, 1]])
    green = zeros(2).row_join(block).col_join((-block.T).row_join(zeros(2)))
    t = symbols('t', real=True)
    massive = (green*(eye(4)+t*green).inv()).applyfunc(factor)
    separated = -t**2/(1+3*t**2+t**4)
    assert factor(massive[0, 3]-separated) == 0
    assert separated.subs(t, 0) == 0 and separated.subs(t, 1) == Rational(-1, 5)
    assert (separated*eye(2)).norm().subs(t, 1)**2/2 == Rational(1, 25)
    # One equal-rank projection on each site of the independent auxiliary fiber.
    first = diag(1, 1, 0, 0)
    column = Matrix([Rational(3, 5), 0, Rational(4, 5), 0])
    second = column*column.T + diag(0, 1, 0, 0)
    assert second**2 == second and second.rank() == 2
    distance_weight = ((first-second)**2).trace()
    assert distance_weight == 2*(first*(eye(4)-second)).trace() == Rational(32, 25)
    # Reshuffle spin/site and the auxiliary projection into the same ordered basis.
    p = diag(first, second, first, second)
    upper = diag(eye(8), zeros(8))
    lower = eye(16)-upper
    for mass in (0, 1, 3):
        source = kronecker_product(massive.subs(t, mass), eye(4))
        commutator = p*source-source*p
        assert (upper*commutator*lower).norm() == (lower*commutator*upper).norm()
        contracted = (upper*commutator*lower).norm()**2
        original = kronecker_product(green, eye(4))
        assert contracted <= (upper*(p*original-original*p)*lower).norm()**2


def check_disjoint_ball_compression():
    # One singular value drops below half its diagonal matrix element
    # through a coupling between different balls; the other three survive.
    mixing = Rational(3, 4)
    between = Matrix([[0, mixing, 0, 0], [mixing, 0, 0, 0],
                      [0, 0, 0, 0], [0, 0, 0, 0]])
    measured = eye(4)+between
    assert sorted(measured.singular_values()) == [Rational(1, 4), 1, 1, Rational(7, 4)]
    lost = sum(1 for value in measured.singular_values() if value < Rational(1, 2))
    assert lost == 1 and lost <= 4*between.norm()**2
    spacing = Rational(1, 9)
    block = kronecker_product(measured/spacing, eye(2))
    green = zeros(8).row_join(-block.T).col_join(block.row_join(zeros(8)))
    site = (eye(16)/2+green).inv()
    square = (site.T*site)[:8, :8]
    count = sum(mult for value, mult in square.eigenvals().items() if value <= (2*spacing)**2)
    assert count == 6
    assert (eye(8)/4+block.T*block)*square == eye(8)

    # Non-neighbor cells of a physical grid can straddle an unrelated fine grid.
    for sites, cubes in ((43, 7), (51, 8)):
        for i in range(sites):
            for j in range(sites):
                apart = abs(i*cubes//sites-j*cubes//sites)
                physical = Rational(min(abs(i-j), sites-abs(i-j)), sites)
                if min(apart, cubes-apart) > 1:
                    assert physical >= Rational(1, cubes)
    assert 8*Rational(27, 1296)**2+2 < 3


def check_fourier_subtraction():
    sites = 8
    # The first three displacements are arbitrary contacts in the one-cell cube.
    weights = {(0, 0, 0, 0): 137, (1, 0, 0, 0): 41, (-1, 1, 1, 0): 53,
               (2, 0, -1, 0): 3, (4, -2, 4, 0): 2}
    first = 1-cos(2*pi/sites)

    def delta(mode, measure):
        return sum(weight*sum(1-cos(2*pi*mode*k/sites) for k in point)
                   for point, weight in measure.items())/4

    def difference(measure):
        return simplify(4*cos(pi/sites)**2*delta(1, measure)-delta(2, measure))

    direct = 0
    for point, weight in weights.items():
        factors = [1-cos(2*pi*k/sites) for k in point]
        stencil = simplify(sum(v*(v-first) for v in factors)/2)
        moment = sum(Rational(k, sites)**2 for k in point)**2
        if max(map(abs, point)) <= 1:
            assert stencil == 0
        else:
            assert stencil >= 4*moment/3
        direct += weight*stencil
    outside = {point: weight for point, weight in weights.items() if max(map(abs, point)) > 1}
    assert difference(weights) == difference(outside) == simplify(direct)

    radius_squared = Rational(3, sites)**2
    squared_distances = {point: sum(Rational(k, sites)**2 for k in point) for point in weights}
    levels = sorted({0, radius_squared, *(d for d in squared_distances.values() if d < radius_squared)})
    layers = sum((high-low)*sum(weight for point, weight in weights.items()
                               if squared_distances[point] >= high)
                 for low, high in zip(levels, levels[1:]))
    assert layers == sum(min(radius_squared, squared_distances[p])*w for p, w in weights.items())
    interior_moment = sum(d*weights[p] for p, d in squared_distances.items() if d <= radius_squared)
    assert layers > interior_moment
    for order in (1, 2, 3, 6):
        for cosine in (Rational(1, 2), Rational(3, 5), Rational(-4, 5), 1):
            diff = order**2*(1-cosine)-(1-chebyshevt(order, cosine))
            assert 0 <= diff <= Rational(order**2*(order**2-1), 6)*(1-cosine)**2
    assert Rational(3, 4)/9/2 == Rational(1, 24)
    assert (Rational(1, 2)-Rational(1, 9))/2 == Rational(7, 36)

    phases = (1, I, Rational(3, 5)+I*Rational(4, 5))
    character = diag(*phases)
    block = Matrix([[2, 3, 1], [1, 0, 2], [0, 2, 4]])
    first_commutator = character*block-block*character
    second_commutator = character*first_commutator-first_commutator*character
    weighted = sum(abs(phases[i]-phases[j])**4*abs(block[i, j])**2
                   for i in range(3) for j in range(3))
    assert simplify(second_commutator.norm()**2-weighted) == 0


def check_chiral_exchange():
    sites = 11
    origin_orbit = (0, 1, 2, 3)
    weights = {}
    for order in permutations(range(4)):
        point = tuple(origin_orbit[k] for k in order)
        opposite = tuple(-x % sites for x in point)
        sign = permutation_sign(order)
        weights[point] = 2+sign
        weights[opposite] = 2-sign
    for point, value in weights.items():
        opposite = tuple(-x % sites for x in point)
        for order in permutations(range(4)):
            rotated = tuple(point[k] for k in order)
            assert weights[rotated] == (value if permutation_sign(order) == 1 else weights[opposite])
    assert all(len(set(point)) < 4 for point in product((-1, 0, 1), repeat=4))
    for momentum, real in (((1, 2, 1, 4), True), ((0, 1, 2, 3), False)):
        histogram = Counter()
        for point, weight in weights.items():
            residue = sum(x*p for x, p in zip(point, momentum)) % sites
            histogram[residue] += weight
        assert all(histogram[r] == histogram[-r % sites] for r in range(sites)) == real
    for degrees in product(range(6), repeat=4):
        if sum(degrees) <= 5:
            assert len(set(degrees)) < 4

    def alternating_monomial(point, degrees):
        return Matrix([[x**degree for degree in degrees] for x in point]).det()

    opposite = tuple(-x for x in origin_orbit)
    assert alternating_monomial(origin_orbit, (0, 1, 2, 3)) == alternating_monomial(opposite, (0, 1, 2, 3)) == 12
    assert alternating_monomial(origin_orbit, (0, 1, 2, 4)) == -alternating_monomial(opposite, (0, 1, 2, 4)) == 72


def check_cell_concentration_bounds():
    curvature = Rational(1, 10**6)
    gradient_error = Rational(1, 400)
    assert 6*curvature < gradient_error**2
    assert 1-17*(39*curvature/8+gradient_error) > Rational(19, 20)
    # Square root of the four-volume ratio of the sampler support and Neumann cube.
    volume_factor = ((2+Rational(13, 4))/24)**2
    assert volume_factor == Rational(49, 1024)
    spinor_factor = Rational(20, 19)*(8*gradient_error+volume_factor)
    assert spinor_factor < Rational(1, 12)
    assert Rational(1, 2)+8+17*spinor_factor < 10

    # The first exterior coordinate has phase 2 theta, with theta = 2 pi/N.
    cosine = symbols('c', real=True)
    first = 1-cosine
    exterior = 1-chebyshevt(2, cosine)
    assert factor(exterior-2*(cosine+1)*first) == 0
    assert factor(exterior*(exterior-first)-2*first**2*(cosine+1)*(2*cosine+1)) == 0

    # One quaternionic chiral pair on normalized spatially constant columns.
    # The unnormalized inverse-square insertion continues to a saturated Gram product.
    strength = symbols('t', positive=True)
    green = Matrix([[0, -strength], [strength, 0]])
    site = (eye(2)/2+green).inv()
    square = simplify(site.T*site)
    assert simplify(square*(strength**2+Rational(1, 4))-eye(2)) == zeros(2)
    weight = square[0, 0]/4
    assert simplify(weight*strength**2-(1-weight)/4) == 0
    sites_per_axis = 30
    exterior_fraction = 1-Rational(3**4, sites_per_axis**4)
    assert exterior_fraction > Rational(143, 144)
    assert limit(weight*strength**2*exterior_fraction, strength, oo) == exterior_fraction/4
    threshold_squared = sites_per_axis**2*square[0, 0]
    probability_factor = threshold_squared/(1-threshold_squared/(4*sites_per_axis**2))
    assert simplify(probability_factor*strength**2/sites_per_axis**2) == 1


def check_relative_index_square():
    # The two auxiliary lines agree at the first site and differ at the second.
    first = Matrix([1, 0])
    rotated = Matrix([Rational(3, 5), Rational(4, 5)])
    variable = kronecker_product(eye(2), diag(first, rotated))
    reference = kronecker_product(eye(2), diag(first, first))
    site_hopping = Matrix([[2, 3], [3, -1]])
    physical = kronecker_product(msigma(1), site_hopping, eye(2))
    on_image = variable.H * physical * variable
    on_reference = reference.H * physical * reference
    comparison = reference.H * variable
    difference = on_reference * comparison - comparison * on_image
    normal = (eye(8) - variable * variable.H) * physical * variable
    assert difference == reference.H * normal and difference != zeros(4)

    mass = symbols('mass', real=True)
    operator = on_image.row_join(mass * comparison.H).col_join(
        (mass * comparison).row_join(-on_reference)
    )
    chirality = kronecker_product(msigma(3), eye(2))
    grading = diag(chirality, -chirality)
    assert grading * operator + operator * grading == zeros(8)
    diagonal = diag(on_image**2 + mass**2 * comparison.H * comparison,
                    on_reference**2 + mass**2 * comparison * comparison.H)
    off_diagonal = zeros(4).row_join(-mass * difference.H).col_join(
        (-mass * difference).row_join(zeros(4))
    )
    assert (operator**2 - diagonal - off_diagonal).applyfunc(factor) == zeros(8)

    # Bound pi by 22/7 in the compact-spinor residual.
    assert 4 * (48 * Rational(22, 7) + 4)**2 < 3 * 180**2
    assert 2 * 180 * 4 == 1440
    energy, measurement = symbols('energy measurement', positive=True)
    threshold = Rational(3, 4) / (measurement**2 + 4 * energy**2 / 3)
    integrand = -2 * energy**4 * (threshold**2).diff(energy)
    assert factor(integrand - 6 * energy**5 / (measurement**2 + 4 * energy**2 / 3)**3) == 0
    assert factor(energy * integrand.subs(measurement, energy)) == Rational(162, 343)


def check_local_mass_compressions():
    # Each two-component block is a quaternionic line. The off-diagonal
    # entries use noncommuting pure quaternions.
    chiral = eye(2).row_join(I * msigma(1)).col_join(
        (I * msigma(2)).row_join(2 * eye(2))
    )
    covariance = zeros(4).row_join(chiral).col_join((-chiral.H).row_join(zeros(4)))
    susceptibility = chiral * chiral.H
    left, right = diag(1, 1, 0, 0), diag(0, 0, 1, 1)
    t, u, v = symbols('t u v', real=True)
    sources = diag(t * left + u * right, v * eye(4))
    polynomial = 1 + v * (2 * t + 5 * u) + 5 * t * u * v**2
    determinant = (eye(8) + covariance * sources).det(method='domain-ge')
    assert factor(determinant - polynomial**2) == 0
    mixed = ((susceptibility * left).trace() * (susceptibility * right).trace() / 4
             - (susceptibility * left * susceptibility * right).trace() / 2)
    mixed = mixed.expand()
    assert mixed == 5 and polynomial.diff(t, u, v, v) == 2 * mixed

    # At unit uniform physical mass the response differentiates the same
    # source polynomial. The trace of a compressed square is different.
    massive = (susceptibility * (eye(4) + susceptibility).inv()).applyfunc(simplify)
    conditional = polynomial.subs({u: 1, v: 1})
    response = ((conditional.diff(t) / conditional)**2 - conditional.diff(t, 2) / conditional).subs(t, 1)
    assert response == ((left * massive * left)**2).trace() / 2 == Rational(49, 169)
    assert ((left * massive**2 * left).trace() / 2).expand() == Rational(54, 169)

    # One zero quartet plus a regular quartet. The source-free weight and
    # increasing inverse must be combined before taking the kernel limit.
    slope = symbols('slope', positive=True)
    regularized = (1 + t * v * slope**2) * (1 + 4 * u * v)
    site_weight = 1 / ((1 + 4 * slope**2) * 17)
    saturated = limit((regularized * site_weight).expand().coeff(t).coeff(u).coeff(v, 2),
                      slope, oo)
    assert saturated == Rational(1, 17)


def check_dynamical_mass_midpoint():
    a, s, mass_squared, step = symbols('a s mass_squared step', positive=True)
    quartet = (s**2 + a**2 * mass_squared * (1 - s**2 / 4)) / 4
    multiplier = quartet.diff(mass_squared) / quartet
    endpoints = quartet.subs(mass_squared, mass_squared + step) * quartet.subs(
        mass_squared, mass_squared - step
    )
    assert factor(endpoints - quartet**2 * (1 - step**2 * multiplier**2)) == 0
    assert quartet.subs(s, 2) == 1
    assert quartet.subs({s: 0, mass_squared: 0}) == 0
    assert Rational(162, 343) / 8 == Rational(81, 1372)

    # Two equally weighted gauge backgrounds, one quartet in each.
    # At squared masses 0, 2, 4 the midpoint identity uses normalized laws.
    singular = (Rational(6, 5), Rational(8, 5))
    weights = [[quartet.subs({a: 1, s: value, mass_squared: mass})
                for value in singular] for mass in (0, 2, 4)]
    partitions = [sum(row) / 2 for row in weights]
    assert partitions == [Rational(1, 2), Rational(3, 4), 1]
    left, middle, right = weights
    affinity = sum((low * high / (4 * partitions[0] * partitions[2]))**Rational(1, 2)
                   for low, high in zip(left, right))
    ratio = (partitions[0] * partitions[2])**Rational(1, 2) / partitions[1]
    field_average = sum((low * high)**Rational(1, 2) for low, high in zip(left, right))
    assert simplify(affinity * ratio) == field_average / (2 * partitions[1]) == Rational(14, 15)

    energy = symbols('energy', nonnegative=True)
    denominator = mass_squared + (1 - a**2 * mass_squared / 4) * energy**2
    physical = (1 - a**2 * energy**2 / 4) / denominator
    assert factor((physical**2).diff(energy) +
                  4 * energy * (1 - a**2 * energy**2 / 4) / denominator**3) == 0
    assert simplify(6 * (2 * pi**2) / (2*pi)**4) == 3 / (4 * pi**2)
    assert simplify(12 * (2 * pi**2) / (8 * (2*pi)**4)) == 3 / (16 * pi**2)


def check_spectral_cross_terms():
    # The site multiplier is positive and fails to commute with both slices.
    profile = Matrix([[4, 1, I], [1, 3, 1], [-I, 1, 4]]) / 6
    high = diag(0, Rational(2, 5), Rational(1, 3))
    middle = diag(0, Rational(3, 5), 0)
    deep = diag(2, 0, 0)
    total, low = high + middle + deep, middle + deep
    difference = ((profile * total)**2 - (profile * low)**2).trace()
    cross_mid = (profile * high * profile * middle).trace()
    cross_deep = (profile * high * profile * deep).trace()
    assert cross_mid > 0 and cross_deep > 0
    assert difference == ((profile * high)**2).trace() + 2 * (cross_mid + cross_deep)
    first = profile * high - high * profile
    second = profile * middle - middle * profile
    assert cross_mid == (profile**2 * high * middle).trace() - (first.H * second).trace() / 2
    assert (high * deep).trace() == 0
    assert (first.H * first).trace() / 2 == (
        (profile**2 * high**2).trace() - ((profile * high)**2).trace()
    )

    transition = symbols('transition', real=True)
    assert (transition**2 + 2 * transition * (1 - transition)).expand() == 2 * transition - transition**2


def check_source_spectrum():
    # Two site positions on a chiral fiber. Spin-pair duplication only repeats the trace.
    kinetic = Matrix([[5, 2], [2, 5]]) / 5
    profile_root = diag(1, 2)
    identity = eye(2)
    response = kinetic.inv()**2 - identity / 4
    localized = profile_root * response * profile_root
    middle = 4 * identity + kinetic * (profile_root.inv()**2 - identity) * kinetic
    bounded_square = 4 * profile_root.inv() * kinetic * middle.inv() * kinetic * profile_root.inv()
    assert kinetic * profile_root != profile_root * kinetic
    assert bounded_square == 4 * (identity + 4 * localized).inv()
    u = symbols('u', real=True)
    derivative = (identity + u * localized).det()
    assert derivative.diff(u).subs(u, 0)**2 - derivative.diff(u, 2).subs(u, 0) == (localized**2).trace()

    profile = diag(0, 1)
    def trace_square(multiplier):
        return ((multiplier * response)**2).trace()

    assert trace_square(profile) == (2 * trace_square(profile + identity)
                                     - trace_square(profile + 2 * identity) + 2 * trace_square(identity))
    # The bounded formula preserves a zero even if the kernel and profile do not commute.
    kinetic = Matrix([[1, 1], [1, 1]]) / 2
    middle = 4 * identity + kinetic * (profile_root.inv()**2 - identity) * kinetic
    endpoint = 4 * profile_root.inv() * kinetic * middle.inv() * kinetic * profile_root.inv()
    assert endpoint.rank() == kinetic.rank() == 1
    assert endpoint * profile_root * Matrix([1, -1]) == zeros(2, 1)


if __name__ == '__main__':
    check_sphere_charge()
    gap = check_rank_and_graph()
    check_mass_transform()
    check_massless_endpoint()
    check_disjoint_ball_compression()
    check_fourier_subtraction()
    check_chiral_exchange()
    check_cell_concentration_bounds()
    check_relative_index_square()
    check_local_mass_compressions()
    check_dynamical_mass_midpoint()
    check_spectral_cross_terms()
    check_source_spectrum()
    print('Bott curvature trace -3 at the pole; integrated charge +1 and adjoint index shift +3.')
    print(f'Rank, polar kernel and original chiral graph verified at singular value {gap}.')
    print('Mass Jacobian and both chiral integrands agree as rational functions.')
    print('Separated two-site contraction: 0 at zero valence mass and 1/25 at unit mass.')
    print('Four compressed channels give one lost channel and six surviving chiral spin modes.')
    print('Fourier lower-bound factors 1/24 and 7/36; the two-mode test kills the unit-cell cube.')
    print('Chirality exchanges under odd permutations. The first possible alternating odd degree is seven.')
    print('The local spinor coefficients are below 1/12 and 10. The uniform chiral pair reaches its saturated exterior Gram weight.')
    print('The relative Dirac square has the normal connection block and the local mass trace gives 162/343.')
    print('The two quaternionic source lines give mixed coefficient 5 and saturated coefficient 1/17.')
    print('The localized second mass response is 49/169. Compressing after squaring gives 54/169.')
    print('At a massless endpoint the two-background midpoint and affinity give 14/15.')
    print('The chiral log coefficient is 3/(4 pi^2) per physical volume. Both profile cross terms are verified.')
    print('The bounded source spectrum reproduces the noncommuting response, the shifted-profile trace and the kernel.')
