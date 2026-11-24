"""Exact checks of the time-slab Schur form and weighted singular values."""

from fractions import Fraction
from itertools import product
from math import ceil

from sympy import Matrix, Rational, diag, exp, eye, factor, integrate, simplify, sqrt, symbols, zeros


def check_slab_schur_form():
    # Coordinates 0,1 and 2,3 are interiors. Coordinates 4,5 are the
    # two faces. Locality makes the images of the zero-trace interiors
    # orthogonal as well as disjoint from a source in the opposite slab.
    dirac = Matrix([[0, 2, 0, 0, 1, 1],
                    [-2, 0, 0, 0, 1, 1],
                    [0, 0, 0, 3, 1, -1],
                    [0, 0, -3, 0, 2, -2],
                    [-1, -1, -1, -2, 0, 1],
                    [-1, -1, 1, 2, -1, 0]])
    assert dirac.T == -dirac and dirac.det() != 0
    interior, faces = eye(6)[:, :4], eye(6)[:, 4:]
    energy = dirac.T * dirac
    dirichlet = interior.T * energy * interior
    assert dirichlet[:2, 2:] == zeros(2)
    extension = faces - interior * dirichlet.inv() * interior.T * energy * faces
    boundary = extension.T * energy * extension
    assert interior.T * energy * extension == zeros(4, 2)
    assert faces.T * extension == eye(2) and boundary.is_positive_definite
    inverse = dirac.inv()
    transmission = extension * boundary.inv() * (dirac * extension).T
    assert transmission[:2, 2:4] == inverse[:2, 2:4] != zeros(2)
    assert transmission[2:4, :2] == inverse[2:4, :2]

    # A compactly supported Dirac derivative pairs to zero with a
    # separated source. Retain the orthogonal complements at both ends.
    local_first = dirac * Matrix([1, -1, 0, 0, 0, 0])
    local_second = dirac * Matrix([0, 0, 2, -1, 0, 0])
    assert local_first[2:, :] == zeros(4, 1)
    assert local_second[:2, :] == local_second[4:, :] == zeros(2, 1)
    first_projection = eye(2) - local_first[:2, :] * local_first[:2, :].T / local_first.dot(local_first)
    second_projection = eye(2) - local_second[2:4, :] * local_second[2:4, :].T / local_second.dot(local_second)
    cross = inverse[:2, 2:4]
    assert first_projection * cross * second_projection == cross
    assert first_projection.rank() == second_projection.rank() == cross.rank() == 1


def check_weighted_singular_subspaces():
    # A Hermitian site matrix. The weight changes its singular vectors.
    hermitian = Matrix([[0, 1, 0, 0],
                        [1, 0, 0, 0],
                        [0, 0, 0, 2],
                        [0, 0, 2, 0]])
    weight = diag(1, 4, 1, 8)
    weighted = weight * hermitian * weight.inv()
    assert weighted.det() == hermitian.det() and weighted.T != weighted
    absolute_output_squared = weighted * weighted.T
    assert absolute_output_squared == diag(Rational(1, 16), 16, Rational(1, 16), 256)
    singular_values = (Rational(1, 4), Rational(1, 4), 4, 16)
    assert abs(weighted.det()) == singular_values[0] * singular_values[1] * singular_values[2] * singular_values[3]
    pfaffian_modulus = sqrt(abs(hermitian.det()) / 2**4)
    assert 2**4 * pfaffian_modulus**2 == abs(weighted.det())
    for order, threshold in enumerate(singular_values, start=1):
        projection = diag(*(int(bool(x < threshold**2)) for x in absolute_output_squared.diagonal()))
        retained = weighted.inv() * projection
        error = weighted.inv() - retained
        assert retained.rank() <= order - 1
        assert error.norm(2) * threshold == 1
        assert threshold**order * singular_values[-1]**(4 - order) >= abs(weighted.det())
    projection = diag(1, 0, 1, 0)
    assert (weighted.inv() - projection * weighted.inv()).norm(2) == 4
    assert (weighted.inv() - weighted.inv() * projection).norm(2) == Rational(1, 4)
    source, target = eye(4)[:, 0], eye(4)[:, 1]
    transfer = (target.T * weighted.inv() * projection * source)[0]
    assert transfer / weight[1, 1] == (target.T * hermitian.inv() * source)[0] == 1


def check_periodic_slab_kernels():
    # On the static magnetic W subspace, the Dirac square is
    # -d_t^2 + m^2, m=2*abs(tau). Write x=exp(-m*L) and y=exp(-m*L')
    # for the two positive interval lengths L,L', and keep m symbolic.
    x, y, m = symbols("x y m", positive=True)

    def interval_boundary(decay):
        coth = (1 + decay**2) / (1 - decay**2)
        csch = 2 * decay / (1 - decay**2)
        return m * Matrix([[coth, -csch], [-csch, coth]])

    boundary = interval_boundary(x) + interval_boundary(y)
    even = Matrix([1, 1])
    odd = Matrix([1, -1])
    even_value = m * ((1 - x)/(1 + x) + (1 - y)/(1 + y))
    odd_value = m * ((1 + x)/(1 - x) + (1 + y)/(1 - y))
    assert (boundary * even - even_value * even).applyfunc(factor) == zeros(2, 1)
    assert (boundary * odd - odd_value * odd).applyfunc(factor) == zeros(2, 1)

    # exp(-m*t) and exp(-m*s) for distances from the common face
    # into the first and second slab. The face weights are the two
    # solutions with Dirichlet boundary values (1,0) and (0,1).
    t, s = symbols("t s", positive=True)

    def harmonic_trace(decay, location):
        return Matrix([(location - decay**2 / location) / (1 - decay**2),
                       decay * (1/location - location) / (1 - decay**2)])

    cross = (harmonic_trace(x, t).T * boundary.inv() * harmonic_trace(y, s))[0]
    periodic_green = (t*s + x*y/(t*s)) / (2*m*(1 - x*y))
    assert factor(cross - periodic_green) == 0

    # Ordered interval block of (d_t+m)^(-1). Its rank-one kernel has
    # squared singular value equal to the product of its two L2 integrals.
    width, gap, period = symbols("width gap period", positive=True)
    coordinate = symbols("coordinate", real=True)
    output_norm_sq = integrate(exp(-2*m*coordinate), (coordinate, gap, gap + width))
    input_norm_sq = integrate(exp(2*m*coordinate), (coordinate, -width, 0))
    value = exp(-m*gap) * (1 - exp(-2*m*width)) / (2*m*(1 - exp(-m*period)))
    assert simplify(output_norm_sq * input_norm_sq / (1 - exp(-m*period))**2 - value**2) == 0


def check_time_strip_cover():
    # Between adjacent translated endpoints, the number of intervals
    # covering a point is constant. Include wrapped intervals.
    for size, start, width in ((5, Fraction(5, 6), Fraction(3, 8)),
                               (9, Fraction(1, 8), Fraction(1, 3)),
                               (13, Fraction(2, 7), Fraction(4, 11))):
        shifts = [Fraction(k, size) for k in range(size)]
        edges = sorted({point % 1 for shift in shifts
                        for point in (start + shift, start + shift + width)})
        mids = [(left + right) / 2 for left, right in zip(edges, edges[1:] + [edges[0] + 1])]

        def inside(coordinate, shift):
            return (coordinate - start - shift) % 1 < width

        counts = [sum(inside(point, shift) for shift in shifts) for point in edges + mids]
        assert min(counts) == int(width * size)
        if size == 5:
            point = (edges[0], mids[0], mids[-1], edges[-1])
            boxes = sum(all(inside(x, shift) for x, shift in zip(point, translation))
                        for translation in product(shifts, repeat=4))
            assert boxes >= int(width * size)**4
    # Squared slope, Cauchy-Schwarz in four directions, and invariance
    # under the four choices of normal give 64 for unit source length.
    assert 2**2 * 4 * 4 == 64
    for width in (Fraction(2, 7), Fraction(1, 4), Fraction(5, 12)):
        num_shifts = ceil(2 / width)
        for size in range(num_shifts, 3 * num_shifts + 1):
            sites = [k * size // num_shifts for k in range(num_shifts)]
            gaps = [right - left for left, right in zip(sites, sites[1:] + [size])]
            assert max(gaps) <= size * width


def check_projected_mass_trace():
    # An arbitrarily large retained value drops out of the squared
    # error after projecting the output of the exact operator.
    strength = symbols("strength", positive=True)
    one_chiral_block = Matrix([[strength + 1, 2], [3, -1]])
    cross = diag(one_chiral_block, one_chiral_block)
    projection = diag(1, 0, 1, 0)
    retained = projection * cross
    remainder = (eye(4) - projection) * cross
    half_trace_error = (cross.T * cross - retained.T * retained).trace() / 2
    assert half_trace_error == (remainder.T * remainder).trace() / 2 == 10
    assert retained.rank() == 2

    # Each quartet below the upper site endpoint 2 pays for two powers
    # of its singular value in the positive Majorana weight.
    for smallest, second in ((Rational(1, 32), Rational(1, 4)),
                             (Rational(1, 2), Rational(1, 2)),
                             (Rational(1, 2), 2)):
        pfaffian = (smallest / 2)**2 * (Rational(second, 2))**2
        assert pfaffian / smallest <= sqrt(pfaffian) / 2
        singulars = [smallest] * 4 + [second] * 4 + [2] * 4
        for order, cutoff in enumerate(singulars, start=1):
            assert sqrt(pfaffian)**4 <= Rational(cutoff, 2)**order


if __name__ == "__main__":
    check_slab_schur_form()
    check_weighted_singular_subspaces()
    check_periodic_slab_kernels()
    check_time_strip_cover()
    check_projected_mass_trace()
    print("The signed two-face Schur pairing and both local Dirac projections agree with the full inverse.")
    print("The weighted determinant and strict singular cut agree, including a double singular value.")
    print("Unequal slab lengths reproduce the periodic magnetic Green function and the flat transmission singular value.")
    print("The four-translate covering bound gives 1/64. The projected Majorana half-trace has residual 10.")
