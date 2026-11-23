"""Exact finite-block tests for physical Dirac poles and the Haar exchange."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, isqrt, prod

from sympy import I, Matrix, Rational, diag, eye, kronecker_product, zeros
from sympy.physics.matrices import msigma


def exact(matrix):
    return matrix.applyfunc(lambda value: value.expand(complex=True))


def assert_equal(left, right):
    assert exact(left-right).is_zero_matrix


def assert_positive(matrix, strict=False):
    assert_equal(matrix, matrix.H)
    for size in range(1, matrix.rows+1):
        for rows in combinations(range(matrix.rows), size):
            minor = matrix.extract(rows, rows).det().expand(complex=True)
            assert minor > 0 if strict else minor >= 0


def check_crossings_and_resolvents():
    # A reducing subspace of a self-adjoint Dirac matrix, in its energy basis.
    energies = (Rational(-1, 3), 0, 0, Rational(1, 3), 2)
    kinetic = -I * diag(*energies)
    average = Matrix([[1, 2, 1, 0, I], [0, 1, 2, 1, 0], [1, I, 0, 1, 1]]) / 5
    site_identity = eye(average.rows)
    fine_identity = eye(average.cols)
    assert_positive(site_identity-average*average.H, strict=True)
    assert not exact(average.H*average*kinetic-kinetic*average.H*average).is_zero_matrix
    lifted = kinetic + 2*average.H*average

    def block(z):
        inverse = exact((lifted+z*fine_identity).inv())
        reconstruction = exact(2*inverse*average.H)
        site = exact(2*site_identity-2*average*reconstruction)
        return inverse, reconstruction, site

    for energy in sorted(set(energies) | {Rational(-1, 7), Rational(1, 2)}):
        inverse, reconstruction, site = block(I*energy)
        unitary = site_identity-site
        derivative = exact(-4*I*average*inverse**2*average.H)
        velocity = exact(I*unitary.H*derivative)
        assert_equal(unitary.H*unitary, site_identity)
        assert_equal(velocity, reconstruction.H*reconstruction)
        assert_positive(velocity)
        assert_equal((kinetic+I*energy*fine_identity)*reconstruction, average.H*site)
        where = [i for i, value in enumerate(energies) if value == energy]
        nullspace = site.nullspace()
        assert len(nullspace) == len(where)
        if not where:
            continue
        columns = Matrix.hstack(*nullspace)
        gram = exact(columns.H*velocity*columns)
        assert_positive(gram, strict=True)
        assert_positive(exact(gram-columns.H*columns))
        eigenprojection = diag(*(int(value == energy) for value in energies))
        residue = exact(columns*gram.inv()*columns.H)
        assert_equal(residue, average*eigenprojection*average.H)
        assert_equal(reconstruction*residue*reconstruction.H, eigenprojection)
        if len(where) == 2:
            assert gram[0, 1] != 0
            # Correcting by the Gram matrix matters even for site-orthogonal projection.
            assert not exact(residue-columns*(columns.H*columns).inv()*columns.H).is_zero_matrix

    massless = block(0)[2]
    squared_site = exact(massless.H*massless)
    assert_equal(massless*massless.H, squared_site)
    gap_bound_squared = max(1, (lifted.inv().H*lifted.inv()).trace().simplify())
    c = Rational(1, 64)/gap_bound_squared**2
    C = 4*gap_bound_squared*((1+6*gap_bound_squared)**2+Rational(9, 4))
    selected = Matrix([[Rational(3, 5), 4*I/5, 0], [0, 0, 1]])
    assert selected*selected.H == eye(2)
    assert not exact(selected.H*selected*squared_site-squared_site*selected.H*selected).is_zero_matrix
    for mass in (Rational(1, 101), Rational(1, 3), 1):
        inverse, reconstruction, site = block(mass)
        physical_inverse = (kinetic+mass*fine_identity).inv()
        assert_equal(physical_inverse*average.H, reconstruction*site.inv())
        assert_equal(site.inv(), site_identity/2+average*physical_inverse*average.H)
        physical = exact(average*physical_inverse.H*physical_inverse*average.H)
        comparison = exact((squared_site+mass**2*site_identity).inv())
        lower = exact(physical+site_identity/4-c*comparison)
        upper = exact(C*comparison-physical)
        for difference in (lower, upper):
            assert_positive(difference)
            assert_positive(exact(selected*difference*selected.H))


def check_torus_index():
    # Axes 0..3 carry the base orientation, 4..7 the dual orientation.
    coefficient = 0
    for order in permutations(range(4)):
        word = [slot for axis in order for slot in (axis, 4+axis)]
        swaps = sum(left > right for i, left in enumerate(word) for right in word[i+1:])
        coefficient += (-1)**swaps
    assert 3*coefficient == 3*factorial(4)

    gamma = [kronecker_product(msigma(1), msigma(i)) for i in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(2), eye(2)))
    chirality = prod(gamma, start=eye(4))
    clifford = [I*chirality*matrix for matrix in gamma] + [chirality]
    alternating = 0
    for order in permutations(range(4)):
        swaps = sum(i > j for k, i in enumerate(order) for j in order[k+1:])
        tangent = prod((clifford[i] for i in order), start=eye(4))
        assert tangent.trace() == 0
        alternating += (-1)**swaps * (clifford[4]*tangent).trace()/32
    assert alternating == 3
    south_preimages = [point for point in product((0, 1), repeat=4) if 2*sum(point)-1 < 0]
    assert south_preimages == [(0, 0, 0, 0)]


def check_stabilized_chiral_family():
    # Positive and negative fine chiralities have dimensions two and three.
    fine_plus, fine_minus = eye(5)[:, :2], eye(5)[:, 2:]
    site_plus = eye(4)[:, :2]
    site_chirality = diag(1, 1, -1, -1)
    average = diag(Matrix([[2, I], [1, 1]]), Matrix([[1, I, 0], [0, 1, 1]]))/4
    extra = Matrix([0, 1])
    for parameter in (0, Rational(1, 3), Rational(-1, 3), I/2):
        chiral = Matrix([[1, 0, 1], [0, parameter, 0]])
        kinetic = zeros(2).row_join(chiral).col_join((-chiral.H).row_join(zeros(3)))
        inverse = exact((kinetic+2*average.H*average).inv())
        site = exact(2*eye(4)-4*average*inverse*average.H)
        projector = exact((eye(4)-site_chirality*(eye(4)-site))/2)
        assert_equal(projector**2, projector)
        assert_equal(projector.H, projector)
        assert projector.rank() == site_plus.cols+1
        columns = Matrix.hstack(*projector.columnspace())
        coordinates = exact((columns.H*columns).inv()*columns.H)
        site_chiral = exact(site_plus.H*site*columns)
        domain_map = exact(coordinates*projector*average*fine_minus)
        target_map = exact(2*site_plus.H*average*inverse*fine_plus)
        assert_equal(site_chiral*domain_map, target_map*chiral)
        fine_extended = chiral.row_join(extra)
        site_extended = site_chiral.row_join(target_map*extra)
        assert fine_extended.rank() == site_extended.rank() == 2
        assert chiral.rank() == site_chiral.rank() == (1 if parameter == 0 else 2)
        fine_kernel = Matrix.hstack(*fine_extended.nullspace())
        images = exact(diag(domain_map, eye(1))*fine_kernel)
        assert_equal(site_extended*images, zeros(2))
        assert images.rank() == site_extended.cols-site_extended.rank() == 2

    charge = Matrix([[0, -1], [1, 0]])
    section = Matrix([1+I, 2-I])
    for opposite in (section, Matrix([2, 3*I])):
        columns = section.row_join(charge*opposite.conjugate())
        other_columns = opposite.row_join(charge*section.conjugate())
        assert_equal(charge*columns.conjugate(), other_columns*charge)


def check_free_phase_density():
    half = Fraction(1, 2)
    periodic = (1, -half, -half)
    shifted = (half, -1, half)

    def grid(axes):
        return Counter(tuple(sorted(point)) for point in product(*axes))

    periodic_grid = grid((periodic,)*4)
    shifted_grid = grid((shifted,)*4)
    double_grid = grid(((1, half, -half, -1, -half, half),)*4)
    union = Counter()
    for axes in product((periodic, shifted), repeat=4):
        union.update(grid(axes))
    assert union == double_grid

    # Enclose 8*pi**2*h_N/9 by rational bounds on the free Wilson-symbol Jacobian.
    def density_interval(points):
        lower = upper = Fraction(0)
        scale = 2**28
        for point, multiplicity in points.items():
            cosines = tuple(map(Fraction, point))
            wilson = 3-sum(cosines)
            square = wilson**2+sum(1-value**2 for value in cosines)
            determinant = wilson*prod(cosines)-sum(
                (1-value**2)*prod(cosines[:i]+cosines[i+1:])
                for i, value in enumerate(cosines)
            )
            floor_root = isqrt((square*scale**2).numerator//(square*scale**2).denominator)
            endpoints = [
                -multiplicity*determinant*scale/(square**2*root)
                for root in (floor_root, floor_root+1)
            ]
            lower += min(endpoints)
            upper += max(endpoints)
        return lower/sum(points.values()), upper/sum(points.values())

    for points, low, high in (
        (periodic_grid, Fraction(1, 10), Fraction(11, 100)),
        (shifted_grid, Fraction(1, 1000), Fraction(1, 500)),
        (double_grid, Fraction(1, 50), Fraction(1, 40)),
    ):
        lower, upper = density_interval(points)
        assert low < lower <= upper < high


def check_transverse_profile():
    # Two-cell free overlap. cos(2*pi*y^1) on a transverse link flips
    # the first momentum bit. At all these momenta the Wilson kernel is w*gamma5.
    signs = (1, -1)
    gamma = [kronecker_product(msigma(1), msigma(i)) for i in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(2), eye(2)))
    chirality = prod(gamma, start=eye(4))
    clifford = [I*chirality*matrix for matrix in gamma]
    points = list(product((0, 1), repeat=4))

    def value(modulated):
        derivatives = {}
        for point in points:
            w = 2*sum(point)-1
            initial = (eye(4)+signs[int(w < 0)]*chirality)/2
            for axis in range(4):
                target = ((1-point[0],)+point[1:]) if axis in modulated else point
                other = 2*sum(target)-1
                final = (eye(4)+signs[int(other < 0)]*chirality)/2
                variation = signs[point[axis]]*clifford[axis]/2
                scale = Fraction(signs[point[axis]], 2*(abs(w)+abs(other))) if w*other > 0 else 0
                block = scale*clifford[axis]
                # Differentiated positive spectral projection and its commutation with H.
                assert final*block+block*initial == block
                assert other*chirality*block-block*w*chirality == final*variation-variation*initial
                derivatives[point, axis] = target, scale
        result = Fraction(0)
        for point in points:
            for order in permutations(range(4)):
                current, weight = point, Fraction(1)
                for axis in reversed(order):
                    current, factor = derivatives[current, axis]
                    weight *= factor
                if current == point:
                    # Alternation cancels the Clifford permutation sign.
                    result -= Fraction(2*signs[int(sum(point) == 0)], 3)*weight
        return result

    assert value(()) == Fraction(99912779, 324135000)
    assert value((1,)) == 0
    assert value((1, 2)) == Fraction(267, 9800)


def check_conditional_exchange():
    # Each real energy stands for a pair of conjugate spin eigenvalues,
    # each with multiplicity two. The one-cell average in this model is the identity.
    N = 3
    floor = Fraction(1, 2*N)
    t = Fraction(1, 3)
    # In the last exterior every admissible completion has a small quartet.
    exteriors = (0, 0, 0, 0, 1, 1, 1, 2, 2)
    spectra = ((0, 2), (Fraction(1, 8), 1), (Fraction(1, 9), Fraction(1, 7)), (1, 2),
               (Fraction(1, 6), 3), (Fraction(1, 10), Fraction(1, 5)), (2, 3),
               (Fraction(1, 8), 1), (Fraction(1, 9), Fraction(1, 6)))
    smooth_weights = (3, 2, 5, 7, 11, 13, 17, 19, 23)
    weights, clipped, factors = [], [], []
    for row, smooth in zip(spectra, smooth_weights):
        squared = [4*Fraction(r, N)**2/(4+Fraction(r, N)**2) for r in row]
        weights.append(smooth*prod(value/4 for value in squared))
        clipped.append(smooth*prod(max(value, floor**2)/4 for value in squared))
        factors.append([min(Fraction(1), value/floor**2) for value in squared])
    assert weights[0] == 0 < clipped[0]
    ratios = [w/v for w, v in zip(weights, clipped)]
    assert ratios == [prod(row) for row in factors]

    def transition(i, j):
        if exteriors[i] != exteriors[j]:
            return 0
        return clipped[j]/sum(w for ext, w in zip(exteriors, clipped) if ext == exteriors[i])

    size = len(spectra)
    good = [i for i, row in enumerate(spectra) if row[0] >= 1]
    good_mass = sum(weights[i] for i in good)/sum(weights)
    chance = [sum(transition(i, j) for j in good) for i in range(size)]
    assert chance[-1] == chance[-2] == 0
    for i in range(size):
        assert sum(transition(i, j) for j in range(size)) == 1
        for j in range(size):
            assert clipped[i]*transition(i, j) == clipped[j]*transition(j, i)
    for j in (1, 2):
        retained = [prod(row[j:]) for row in factors]
        acceptance = [
            sum(transition(i, k)*min(1, ratios[k]/retained[i]) for k in range(size))
            for i in range(size)
        ]
        assert all(full >= gap for full, gap in zip(acceptance, chance))
        assert acceptance[-1] > 0
        for p in (0, 1, 2):
            total = sum(weights[i]*chance[i]/row[0]**p for i, row in enumerate(spectra)
                        if 0 < row[0] and row[j-1] < t)/sum(weights)
            assert 0 < total <= 2**(2*j)*t**(2*j-p)*good_mass
            with_persistent_modes = sum(
                weights[i]*acceptance[i]/row[0]**p for i, row in enumerate(spectra)
                if 0 < row[0] and row[j-1] < t
            )/sum(weights)
            assert total < with_persistent_modes <= 2**(2*j)*t**(2*j-p)
        farthest = sum(weights[i]*chance[i]/row[j-1]**(2*j) for i, row in enumerate(spectra)
                       if 0 < row[0] and row[j-1] < t)/sum(weights)
        assert 0 < farthest <= 2**(2*j)*good_mass
        if j == 1:
            actions = (13, 11, 9, 8, 31, 30, 35, 60, 57)
            change = max(abs(actions[i]-actions[k]) for i in range(size) for k in range(size)
                         if exteriors[i] == exteriors[k])
            with_action = sum(weights[i]*actions[i]*acceptance[i]/row[0]
                              for i, row in enumerate(spectra) if 0 < row[0] < t)
            assert 0 < with_action <= 4*t*sum(w*(action+change) for w, action in zip(weights, actions))


if __name__ == '__main__':
    check_crossings_and_resolvents()
    print('Five exact physical modes, including a double crossing. Gram residues and continuum projections agree.')
    print('Three positive masses, a massless kernel, and noncommuting rows: both resolvent inequalities hold.')
    check_torus_index()
    check_stabilized_chiral_family()
    print('Torus index integral +3; free Wilson sign and the stabilized chiral kernel at a rank jump agree.')
    check_free_phase_density()
    print('Free phase density: exact 3- and 6-cell enclosures; all 16 shifted three-cell grids tile the six-cell grid.')
    check_transverse_profile()
    print('Two-cell free overlap: the two transverse cosine insertions give 267/9800 in units of 9/(8*pi**2).')
    check_conditional_exchange()
    print('Clipped conditional resampling: one and two quartets, null sector, and exterior with zero gap probability.')
