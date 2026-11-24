"""Exact checks for the non-Abelian quartic Ward calculations."""

from itertools import combinations, permutations, product
from math import factorial

from sympy import (
    I, Matrix, Rational, cos, diag, diff, eye, kronecker_product, limit, oo,
    sin, sinh, symbols, trigsimp, zeros,
)
from sympy.physics.matrices import msigma


spin = eye(4)
gamma = tuple(kronecker_product(msigma(2), msigma(j)) for j in (1, 2, 3))
gamma += (kronecker_product(msigma(1), eye(2)),)
charge = gamma[1] * gamma[3]
color = [eye(3)[:, j] for j in range(3)]
adjoint = [Matrix.hstack(*(v.cross(w) for w in color)) for v in color]
color_spin_charge = kronecker_product(eye(3), charge)
dirac_links = [kronecker_product(t, g) for g in gamma for t in adjoint]


def check_published_inputs():
    t = symbols("t", real=True)
    cube_sum = -diff(1 / (4 * sin(t / 2)**2), t) / 2
    vector = 4 * sin(t / 2)**2 * cube_sum
    assert trigsimp(vector * 2 * sin(t / 2) - cos(t / 2)) == 0
    for eigenvalue in (-1, 1):
        propagator = Rational(1, 2) - I * eigenvalue * vector
        kinetic = 1 - cos(t) + I * eigenvalue * sin(t)
        half_angle = kinetic.subs({cos(t): 1-2*sin(t/2)**2, sin(t): 2*sin(t/2)*cos(t/2)})
        assert trigsimp((half_angle * propagator).expand()) == 1
        # Physical continuum image of a dressed coarse column. Midpoint
        # reconstruction has zero first derivative, by inversion.
        cell = 2*sin(t/2)/t
        lift = cell*kinetic / (I*eigenvalue*t) / (1-kinetic/2)**Rational(1, 2)
        assert lift.series(t, 0, 2).removeO() == 1-I*eigenvalue*t/4
    # Craig's order average through t^2, including reversed coordinate runs.
    runs = (adjoint[0], -2*adjoint[1], 3*adjoint[2], adjoint[0] + adjoint[2])
    diagonal = sum((v*v/2 for v in runs), zeros(3))
    averaged = zeros(3)
    for order in permutations(runs):
        averaged += diagonal + sum((left*right for left, right in combinations(order, 2)), zeros(3))
    assert averaged / factorial(4) == sum(runs, zeros(3))**2 / 2
    # Linear precision of the two translates of the hat on each unit interval.
    n, u = symbols("n u")
    assert (n*(1-u) + (n+1)*u - (n+u)).expand() == 0
    # A first variation of the spectral projector in Craig's gauged frame.
    # Rational unit vector of weights, with noncommuting position matrices.
    phi = [Rational(1, 3), Rational(2, 3), Rational(2, 3)]
    positions = (adjoint[0], adjoint[1], -adjoint[0] + adjoint[2])
    frame = Matrix.vstack(*(p*eye(3) for p in phi))
    projector = frame*frame.T
    defect = Matrix.vstack(*(Matrix.hstack(*(
        p*q*(x*y-y*x)/2 for q, y in zip(phi, positions)
    )) for p, x in zip(phi, positions)))
    mean = sum((p*p*x for p, x in zip(phi, positions)), zeros(3))
    expected = Matrix.vstack(*(p*(x*mean-mean*x)/2 for p, x in zip(phi, positions)))
    assert frame.T * defect * frame == zeros(3)
    assert (eye(9)-projector) * defect * frame == expected


# The exterior algebra has twelve gluino generators and one parameter.
# A monomial is the bit mask of its increasing list of generators.
def add_monomial(result, mask, value):
    if value:
        result[mask] = result.get(mask, 0) + value
        if result[mask] == 0:
            del result[mask]


def wedge(left, right):
    result = {}
    for first, first_value in left.items():
        for second, second_value in right.items():
            if first & second:
                continue
            rest = first
            sign = 1
            while rest:
                bit = rest & -rest
                if bin(second & (bit-1)).count("1") % 2:
                    sign = -sign
                rest -= bit
            add_monomial(result, first | second, sign * first_value * second_value)
    return result


def linear_combination(weighted):
    result = {}
    for scale, polynomial in weighted:
        for mask, value in polynomial.items():
            add_monomial(result, mask, scale * value)
    return result


def apply_matrix(matrix, vector):
    return [linear_combination((x, vector[j]) for j, x in enumerate(row) if x)
            for row in matrix.tolist()]


def pairing(left, matrix, right):
    return linear_combination((1, wedge(x, y)) for x, y in zip(left, apply_matrix(matrix, right)))


def check_three_fermion_terms():
    chi = [{1 << j: 1} for j in range(12)]
    parameter = {1 << 12: 1}
    currents = [linear_combination([(Rational(1, 2), pairing(chi, color_spin_charge * d, chi))])
                for d in dirac_links]
    quarter = Rational(1, 4)
    for spin_index in range(4):
        xi = spin[:, spin_index]
        gamma_xi = [kronecker_product(v, g * xi) for g in gamma for v in color]
        rows = [u.T * color_spin_charge.T for u in gamma_xi]
        delta_a = [linear_combination([(-1, wedge(apply_matrix(row, chi)[0], parameter))])
                   for row in rows]
        fierz = linear_combination((1, wedge(j, v)) for j, v in zip(currents, delta_a))
        assert not fierz
        # In the coefficient A chi^3, testing the twelve link directions is exhaustive.
        for d in dirac_links:
            dchi = apply_matrix(d, chi)
            # Use the globally compatible representative. The equation-of-motion
            # symmetry contributes half the link correction and the current term.
            delta1_a = [linear_combination([(2*quarter, wedge(apply_matrix(row, dchi)[0], parameter))])
                        for row in rows]
            delta1_chi = [{} for _ in chi]
            delta0_d = [{} for _ in chi]
            delta0_d_dchi = [{} for _ in chi]
            for link, tangent in enumerate(dirac_links):
                tangent_chi = apply_matrix(tangent, chi)
                tangent_dchi = apply_matrix(tangent, dchi)
                current_xi = wedge(currents[link], parameter)
                for j in range(12):
                    variation = wedge(delta_a[link], tangent_chi[j])
                    delta0_d[j] = linear_combination([(1, delta0_d[j]), (1, variation)])
                    delta0_d_dchi[j] = linear_combination([
                        (1, delta0_d_dchi[j]), (1, wedge(delta_a[link], tangent_dchi[j]))
                    ])
                    delta1_chi[j] = linear_combination([
                        (1, delta1_chi[j]), (quarter, variation), (-quarter*gamma_xi[link][j], current_xi)
                    ])
            # Differentiate the actual quartic fermion action -chi^T C d^2 chi/4.
            variation = [
                (-quarter, pairing(chi, color_spin_charge, delta0_d_dchi)),
                (-quarter, pairing(chi, color_spin_charge*d, delta0_d)),
                (1, pairing(dchi, color_spin_charge, delta1_chi)),
            ]
            variation.extend((1, wedge(j, v)) for j, v in zip(currents, delta1_a))
            assert not linear_combination(variation)


def check_one_fermion_terms():
    # A polynomial in all twelve commuting link logarithms tests all cubic monomials.
    a = [Matrix(symbols(f"x{mu}_0:3")) for mu in range(4)]
    d = sum((k*v for k, v in zip((x for row in a for x in row), dirac_links)), zeros(12))
    strength_variation = zeros(12, 4)
    gradient = [zeros(3, 1) for _ in a]
    potential = 0
    for mu, nu in combinations(range(4), 2):
        f = a[mu].cross(a[nu])
        potential += f.dot(f)/2
        gradient[mu] += a[nu].cross(f)
        gradient[nu] -= a[mu].cross(f)
        strength_variation -= kronecker_product(f, gamma[mu]*gamma[nu])
    assert all((diff(potential, x)-g).expand() == 0
               for row, grad in zip(a, gradient) for x, g in zip(row, grad))
    gauge = sum((kronecker_product(grad, g) for grad, g in zip(gradient, gamma)), zeros(12, 4))
    assert (d*strength_variation-gauge).expand() == zeros(12, 4)
    assert (d.T*color_spin_charge-color_spin_charge*d).expand() == zeros(12)
    sample = {x: int(row == j and row < 2) for row, values in enumerate(a) for j, x in enumerate(values)}
    assert potential.subs(sample) == Rational(1, 2)
    return potential.subs(sample)


def check_reduced_closure():
    for i, j in product(range(4), repeat=2):
        u, v = spin[:, i], spin[:, j]
        translation = [2*(v.T*charge*g*u)[0] for g in gamma]
        for rho, sigma in combinations(range(4), 2):
            commutator = gamma[rho]*gamma[sigma] - gamma[sigma]*gamma[rho]
            for mu, g in enumerate(gamma):
                actual = (v.T*charge*(commutator*g-g*commutator)*u)[0]/2
                assert actual == int(sigma == mu)*translation[rho] - int(rho == mu)*translation[sigma]
        # Coefficient of theta * zeta * xi for chi = theta*w.
        factors = []
        for rho, g in enumerate(gamma):
            commutator = -sum(((g*h-h*g)*(v*u.T+u*v.T)*charge*h for h in gamma), zeros(4))/2
            factors.append((commutator-translation[rho]*spin)*g)
        assert all(f == factors[0] for f in factors)


def check_cartan_plaquette():
    t = symbols("t", real=True)
    links = Matrix([1, 0, -1, 0])
    forward = Matrix([links[(n+1) % 4] - links[n] for n in range(4)])
    assert list(forward) == [-1, -1, 1, 1]
    # The scalar blocking Hessian on this axis is the periodic nearest-neighbor Laplacian.
    laplacian = Matrix(4, 4, lambda n, m: 2*int(n == m)
                       - int((n+1) % 4 == m) - int((n-1) % 4 == m))
    measured = laplacian * forward.applyfunc(lambda value: 2*sin(value*t/2))
    energy = measured.dot(measured)/8  # one half divided by the four sites
    assert energy == 8*sin(t/2)**2
    assert diff(energy, t, 4).subs(t, 0)/factorial(4) == -Rational(1, 6)


def check_invertible_constant_mode():
    z = symbols("z")
    d = dirac_links[0] + dirac_links[4] + dirac_links[8]
    assert d.H == -d and (color_spin_charge*d).T == -color_spin_charge*d
    assert d.charpoly(z).as_expr() == ((z**2+1)**4*(z**2+4)**2).expand()
    assert d.det() == 16


def check_longitudinal_pair():
    # On the four-site axis the vertex gauge rotations turn successively
    # through T1, T2, -T1, -T2. Their first-order link is a pure gauge.
    axes = (color[0], color[1], -color[0], -color[1])
    assert all(-v.cross(axes[(j+1) % 4])/2 == -color[2]/2
               for j, v in enumerate(axes))
    rotations = (adjoint[0], adjoint[1], -adjoint[0], -adjoint[1])
    omega = diag(*(kronecker_product(rotation, spin) for rotation in rotations))
    shift = Matrix(4, 4, lambda j, k: int((j+1) % 4 == k))
    free = (kronecker_product(eye(4)-(shift+shift.T)/2, eye(12))
            + kronecker_product((shift-shift.T)/2, eye(3), gamma[0]))
    # Expand e^(-t omega) D_0 e^(t omega) on all four constant T3 spinors.
    constant = kronecker_product(Matrix.ones(4, 1), color[2], spin)
    linear = free*omega-omega*free
    quadratic = (omega**2*free+free*omega**2)/2-omega*free*omega
    assert free*constant == zeros(48, 4)
    assert linear*constant == free*omega*constant != zeros(48, 4)
    assert free*omega**2*constant == zeros(48, 4)
    assert quadratic*constant == linear*omega*constant == constant


def check_soft_kinetic_frames():
    direction = Matrix([1, I, 0, 0])
    maxwell = -direction*direction.T
    clifford = gamma[0]+I*gamma[1]
    assert direction.dot(direction) == 0
    assert maxwell.rank() == 1 and clifford.rank() == 2
    assert maxwell**2 == zeros(4) and clifford**2 == zeros(4)
    s = symbols('s', real=True)
    ordinary_plaquette = 4*(sin(s/2)**2-sinh(s/2)**2)
    assert diff(ordinary_plaquette, s, 4).subs(s, 0)/factorial(4) == -Rational(1, 6)


def check_four_gluino_exchange():
    fifth = gamma[0]*gamma[1]*gamma[2]*gamma[3]
    spinors = (Matrix([0, 0, 1, 1]), Matrix([1, 1, 0, 0]),
               Matrix([-1, 1, 0, 0]), Matrix([0, 0, -1, 1]))
    for u, sign, chirality in zip(spinors, (1, -1, 1, -1), (-1, 1, 1, -1)):
        assert (gamma[0]+sign*I*gamma[3])*u == zeros(4, 1)
        assert fifth*u == chirality*u

    def current(left, right):
        return Matrix([(left.T*charge*matrix*right)[0] for matrix in gamma])

    left, right = current(*spinors[:2]), current(*spinors[2:])
    assert left == Matrix([0, -2, -2*I, 0]) and right == Matrix([0, -2, 2*I, 0])
    assert current(spinors[0], spinors[3]) == current(spinors[1], spinors[2]) == zeros(4, 1)
    assert color[0].dot(adjoint[2]*color[1]) == -1
    assert color[0].cross(color[0]) == color[1].cross(color[1]) == zeros(3, 1)
    t = symbols('t', real=True)
    b = (sin(t)/t)**4
    w_squared = ((3*b**2-2*b**3)**2).series(t, 0, 5).removeO()
    assert w_squared == 1-Rational(8, 3)*t**4
    # At p=2t e1, J(0)=1 suffices for the leading plaquette contribution.
    gauge = (4*t**2*w_squared+(4*sin(t)**2)**3).series(t, 0, 7).removeO()
    exchange = (-left.dot(right)/gauge).series(t, 0, 3).removeO()
    assert exchange.coeff(t, -2) == -2 and exchange.coeff(t, 2) == Rational(80, 3)
    sharp = (sin(t/2)*sinh(t/2)/(t/2)**2).series(t, 0, 5).removeO()
    assert sharp == 1-t**4/1440
    assert (exchange/sharp**4).series(t, 0, 3).coeff(t, 2) == Rational(4799, 180)
    second, fourth = symbols('m_2 m_4')
    bump = 1-second*t**2/2+fourth*t**4/24
    smooth = (sharp**3*bump*bump.subs(t, I*t)).series(t, 0, 5).removeO()
    coefficient = (exchange/smooth**4).series(t, 0, 3).coeff(t, 2)
    assert (coefficient-Rational(533, 20)-Rational(2, 3)*(fourth-3*second**2)).expand() == 0


def check_constant_quintic():
    for matrix in gamma:
        assert (charge*matrix).T == charge*matrix
    for triple in combinations(range(4), 3):
        matrix = charge*gamma[triple[0]]*gamma[triple[1]]*gamma[triple[2]]
        assert matrix.T == -matrix
        matching = [powers for powers in product(range(4), repeat=4)
                    if sum(powers) == 3 and all(powers[j] % 2 == int(j in triple) for j in range(4))]
        assert matching == [tuple(int(j in triple) for j in range(4))]

    color_basis = [color[i]*color[j].T+color[j]*color[i].T
                   for i in range(3) for j in range(i, 3)]
    equations = Matrix.hstack(*(Matrix.vstack(*(
        (generator*b-b*generator).reshape(9, 1) for generator in adjoint
    )) for b in color_basis))
    assert equations.rank() == 5
    d = dirac_links[0]+dirac_links[4]+dirac_links[8]
    triple = gamma[0]*gamma[1]*gamma[2]
    cubic = d**3
    three_form = Matrix(3, 3, lambda j, k: (triple.H*cubic[4*j:4*j+4, 4*k:4*k+4]).trace()/4)
    assert three_form == sum((g**2 for g in adjoint), zeros(3)) == -2*eye(3)
    assert (d**2).T*color_spin_charge*d+color_spin_charge*d*d**2 == 2*color_spin_charge*cubic


def check_based_gauge_slice():
    vertices = list(product(range(2), repeat=4))
    gradient = zeros(4*len(vertices), len(vertices)-1)
    constants = zeros(4*len(vertices), 4)
    for j, vertex in enumerate(vertices):
        for axis in range(4):
            row = 4*j+axis
            neighbor = list(vertex)
            neighbor[axis] = 1-neighbor[axis]
            k = vertices.index(tuple(neighbor))
            if j:
                gradient[row, j-1] = -1
            if k:
                gradient[row, k-1] = 1
            constants[row, axis] = 1
    assert gradient.T*constants == zeros(15, 4)
    # The unrooted Laplacian has eigenvalues 4h at Hamming weight h.
    # Its based determinant is the product of the fifteen nonzero eigenvalues / 16.
    assert (gradient.T*gradient).det() == 4**4*8**6*12**4


def check_grid_folding():
    period = 5
    # A compact extension in one frequency coordinate with unit residue sums.
    weights = {-3: Rational(1, 3), -2: Rational(2, 3), -1: 1, 0: 1,
               1: 1, 2: Rational(2, 3), 3: Rational(1, 3)}
    assert all(sum(w for k, w in weights.items() if k % period == residue) == 1
               for residue in range(period))
    coefficients = ((1, 0, -2, 3, 1), (3, 1, 1, -1, 0), (2, -1, 3, 0, 2))

    def convolution(frequencies, factors):
        result = [0] * period
        for k, l, m in product(frequencies, repeat=3):
            i, j, h = k % period, l % period, m % period
            multiplier = i - 2*j + 3*h
            result[(k + l + m) % period] += (
                multiplier * coefficients[0][i] * coefficients[1][j] * coefficients[2][h]
                * factors[k] * factors[l] * factors[m])
        return result

    original = convolution(range(period), [1] * period)
    assert convolution(weights, weights) == original
    assert any(original)


def check_sampled_equation_contact():
    # One real copy of a chiral pair. Spin duplication gives a Majorana quartet.
    r = symbols('r', positive=True)
    response = Matrix([[0, r], [-r, 0]])
    dirac = (eye(2) / 2 + response).inv()
    contact = eye(2) - dirac / 2
    assert (dirac * response - contact).applyfunc(lambda entry: entry.cancel()) == zeros(2)
    assert contact[0, 1].subs(r, 2) == Rational(4, 17)
    weight = (dirac / 2).det().factor()
    assert weight == 1 / (1 + 4*r**2)
    assert (weight * response).applyfunc(lambda x: limit(x, r, oo)) == zeros(2)
    assert (weight * contact).applyfunc(lambda x: limit(x, r, oo)) == zeros(2)


if __name__ == "__main__":
    check_published_inputs()
    print("Bietenholz-Wiese axis propagator, Craig path average, linear precision and projector derivative passed.")
    potential = check_one_fermion_terms()
    print(f"All three-link/one-gluino coefficients vanish. Two noncommuting unit color directions give S_g,4 = {potential}.")
    check_three_fermion_terms()
    print("All 4 x 12 x 220 one-link/three-gluino coefficients vanish for the matched variation.")
    check_reduced_closure()
    print("Reduced commutator: gauge action and a common gluino-equation factor for all 16 parameter pairs.")
    check_cartan_plaquette()
    print("Dressed one-axis lift has slope -i*gamma_1/4. Four-site Cartan plaquette coefficient = -1/6.")
    check_invertible_constant_mode()
    print("Three noncommuting unit color directions: det d = 16, lifting all twelve periodic gluino zero modes.")
    check_longitudinal_pair()
    check_soft_kinetic_frames()
    print("Two noncommuting longitudinal modes give cancelling unit constant-gluino terms on all four spinors.")
    print("The matched Maxwell and Dirac ranks are 1 and 2 on the test cone. The ordinary plaquette defect has coefficient -1/6.")
    check_four_gluino_exchange()
    print("The non-Abelian exchange on the complex shell has pole coefficient -2 and quadratic coefficient 80/3.")
    print("For unit site columns the sharp coefficient is 4799/180. The smooth coefficient includes the bump’s fourth cumulant.")
    check_constant_quintic()
    print("The cubic constant Dirac three-form is spanned by d^3 with color matrix -2 I. The spinor change matches this coefficient.")
    check_based_gauge_slice()
    print("On the 2^4 torus the rooted gradient has rank 15 and all four constant link directions are orthogonal to its image.")
    check_grid_folding()
    check_sampled_equation_contact()
    print("Three input-frequency extensions fold to the original grid operator. The sampled contact has entry 4/17.")
