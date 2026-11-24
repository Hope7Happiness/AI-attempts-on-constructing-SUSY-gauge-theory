"""Exact instanton, curvature-row, radial-integral and local Haar counts."""

from itertools import combinations, product
from math import factorial, prod

from sympy import Matrix, Rational, diag, diff, eye, integrate
from sympy import kronecker_product, simplify, symbols, zeros
from sympy.physics.matrices import msigma


def instanton_forms(duality):
    """Magnetic pairs (23,31,12) and their oriented Hodge duals."""
    forms = []
    for axis, (first, second) in enumerate(((1, 2), (2, 0), (0, 1))):
        form = zeros(4)
        form[first, second], form[second, first] = 1, -1
        form[axis, 3], form[3, axis] = duality, -duality
        forms.append(form)
    return forms


def check_instanton(duality):
    coordinates = symbols("x1:5", real=True)
    denominator = 1 + sum(x**2 for x in coordinates)
    forms = instanton_forms(duality)
    potential = [
        Matrix([2 * sum(form[mu, nu] * coordinates[nu] for nu in range(4))
                for form in forms]) for mu in range(4)
    ]
    curvature = [
        [Matrix([-4 * form[mu, nu] for form in forms]) for nu in range(4)]
        for mu in range(4)
    ]
    for mu, nu in combinations(range(4), 2):
        numerator = denominator * (
            potential[nu].diff(coordinates[mu]) - potential[mu].diff(coordinates[nu])
        )
        numerator += 2 * (coordinates[nu]*potential[mu] - coordinates[mu]*potential[nu])
        numerator += potential[mu].cross(potential[nu])
        assert numerator.applyfunc(lambda entry: entry.expand()) == curvature[mu][nu]
    for nu in range(4):
        divergence = zeros(3, 1)
        for mu in range(4):
            divergence += potential[mu].cross(curvature[mu][nu])
            divergence -= 4 * coordinates[mu] * curvature[mu][nu]
        assert divergence.applyfunc(lambda entry: entry.expand()) == zeros(3, 1)


def check_curvature_rows(chirality):
    gamma = [kronecker_product(msigma(2), msigma(axis)) for axis in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(1), eye(2)))
    projector = (eye(4) + chirality*gamma[0]*gamma[1]*gamma[2]*gamma[3])/2

    def clifford(form):
        return sum((form[mu, nu]*gamma[mu]*gamma[nu]
                    for mu, nu in combinations(range(4), 2)), zeros(4))

    mode = Matrix.vstack(*(clifford(form)*projector for form in instanton_forms(-chirality)))
    spectator = Matrix.vstack(zeros(4), zeros(4), gamma[0]*gamma[1]*projector)
    assert mode.H*mode == 12*projector
    assert mode.H*spectator == 2*projector
    reflection = diag(1, 1, 1, -1)
    opposite_mode = []
    shear = []
    for form in instanton_forms(chirality):
        assert clifford(form)*projector == zeros(4)
        reflected = reflection*form*reflection
        assert clifford(reflected) == gamma[3]*clifford(form)*gamma[3]
        opposite_mode.append(clifford(form)*gamma[3]*projector)
        shear.append(gamma[3]*clifford((form-reflected)/2)*projector)
    opposite_mode = Matrix.vstack(*opposite_mode)
    shear = Matrix.vstack(*shear)
    assert 2*shear == -opposite_mode
    assert opposite_mode.H*opposite_mode == 12*projector


def check_radial_integrals():
    r, t = symbols("r t", positive=True)
    # Remove pi^2. The substitutions are u=r^2 and t=u/(1+u).
    mode_squared = 192 * integrate(t*(1-t), (t, 0, 1))
    assert mode_squared == 32 and mode_squared/6 == Rational(16, 3)
    bulk = r**3/(1+r**2)**4
    after_parts = 2*r**5/(1+r**2)**5
    assert simplify(bulk - diff(r*bulk, r)/4 - after_parts) == 0
    integrand = t**2*(1-t)/2
    assert -384*integrate(integrand, (t, 0, Rational(1, 2))) == -5
    assert -384*integrate(integrand, (t, 0, 1)) == -16


def check_cube_counts():
    for sizes in ((2, 2, 2, 2), (3, 4, 5, 6), (5, 3, 2, 4)):
        vertices = list(product(*(range(length) for length in sizes)))
        edges = [(vertex, axis) for vertex in vertices for axis in range(4)
                 if vertex[axis]+1 < sizes[axis]]
        # Connect each non-origin vertex to its predecessor in the last nonzero axis.
        tree = set()
        for vertex in vertices[1:]:
            axis = max(index for index, coordinate in enumerate(vertex) if coordinate)
            start = list(vertex)
            start[axis] -= 1
            tree.add((tuple(start), axis))
        assert tree <= set(edges) and len(tree) == len(vertices)-1
        free = 3*prod(sizes) - sum(prod(sizes)//length for length in sizes) + 1
        assert len(set(edges)-tree) == free
        vertical_plaquettes = [(vertex, axis) for vertex, axis in edges
                               if axis < 3 and vertex[3]+1 < sizes[3]]
        expected = sum((sizes[axis]-1)*(sizes[3]-1)*prod(sizes)//(sizes[axis]*sizes[3])
                       for axis in range(3))
        assert len(vertical_plaquettes) == expected
        omitted = {vertices[0], vertices[len(vertices)//2], vertices[-1]}
        removed = sum(vertex in omitted for vertex, _ in vertical_plaquettes)
        assert removed <= 3*len(omitted)
    assert Rational(3, 2)*3*4 == 18


def check_translated_pulses():
    # These are actual offsets and signs in a pulse group, in multiples of L.
    for order in (3, 4, 5, 8):
        signed_offsets = [(index, (-1)**index.bit_count()) for index in range(2**order)]
        for power in range(order):
            assert sum(sign * offset**power for offset, sign in signed_offsets) == 0
        first_moment = sum(sign * offset**order for offset, sign in signed_offsets)
        assert first_moment == (-1)**order * factorial(order) * 2**(order*(order-1)//2)
    # Cell threshold N^(-3/2), hole radius N^(7/8), and sqrt(V)=N^2.
    assert Rational(3, 2)-2*Rational(7, 8) == -Rational(1, 4)
    assert 2-3*Rational(7, 8) == -Rational(5, 8)


if __name__ == "__main__":
    for duality in (-1, 1):
        check_instanton(duality)
        check_curvature_rows(duality)
    check_radial_integrals()
    check_cube_counts()
    check_translated_pulses()
    print("Both BPST curvatures and all eight covariant divergences verified identically.")
    print("The component overlap is 16 pi^2/3; the shear derivative is in [-16,-5] pi^2.")
    print("Three rectangular Haar counts and the local rate coefficient 18 verified.")
    print("Four signed pulse groups cancel all moments below orders 3, 4, 5 and 8.")
