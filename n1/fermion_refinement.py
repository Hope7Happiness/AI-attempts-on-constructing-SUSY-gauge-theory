"""Exact Majorana source polynomials, gapped determinants and measure comparison."""

from functools import lru_cache
from itertools import combinations

from sympy import Matrix, Rational, diag, eye, kronecker_product, symbols, zeros


def pfaffian_minors(matrix):
    assert matrix.T == -matrix

    @lru_cache(None)
    def pf(indices):
        if not indices:
            return 1
        first, rest = indices[0], indices[1:]
        return sum((-1)**i * matrix[first, j] * pf(rest[:i]+rest[i+1:])
                   for i, j in enumerate(rest) if matrix[first, j])

    return pf


def append_sources(kinetic, coupling, contact):
    return kinetic.row_join(coupling.T).col_join((-coupling).row_join(contact))


def check_majorana_sources(mass):
    # One constant mode and a real sine/cosine pair, four spin components each.
    derivative = Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]])
    gamma = diag(1, 1, -1, -1)
    charge = zeros(2).row_join(eye(2)).col_join((-eye(2)).row_join(zeros(2)))
    fine_charge, site_charge = (kronecker_product(eye(n), charge) for n in (3, 2))
    dirac = kronecker_product(derivative, gamma) + mass*eye(12)
    rows = Matrix([[Rational(1,2), Rational(1,3), 0],
                   [Rational(1,2), 0, Rational(1,3)]])
    block = kronecker_product(rows, eye(4))
    fine = dirac + 2*block.T*block
    site = 2*eye(8) - 4*block*fine.inv()*block.T
    assert fine.det() != 0
    if mass:
        assert site.inv() == eye(8)/2 + block*dirac.inv()*block.T
    else:
        assert dirac.rank() == 8 and site.rank() == 4
    site_factor = pfaffian_minors(fine_charge*fine)(tuple(range(12)))
    site_factor /= pfaffian_minors(2*site_charge)(tuple(range(8)))
    fine_pf = pfaffian_minors(append_sources(fine_charge*dirac, block, zeros(8)))
    site_pf = pfaffian_minors(append_sources(site_charge*site, eye(8), -site_charge.inv()/2))
    first_saturated = None
    for degree in range(0, 9, 2):
        for labels in combinations(range(8), degree):
            left = fine_pf(tuple(range(12))+tuple(12+i for i in labels))
            right = site_factor * site_pf(tuple(range(8))+tuple(8+i for i in labels))
            assert left == right
            if left != 0 and first_saturated is None:
                first_saturated = (labels, left)
    return first_saturated


def check_arbitrary_source_rows():
    plane = Matrix([[0, 1], [-1, 0]])
    fine_charge = diag(plane, plane, -plane, -plane)
    site_charge = diag(plane, -plane)
    chiral = diag(0, 0, 2, 2)
    dirac = zeros(4).row_join(-chiral.T).col_join(chiral.row_join(zeros(4)))
    average = (eye(2) / 2).row_join(eye(2) / 3)
    block = diag(average, average)
    rows = eye(8)
    probes = Matrix.vstack(rows[0, :] + rows[2, :], rows[1, :] + 2 * rows[3, :],
                           rows[4, :] - rows[6, :], rows[5, :] + rows[7, :],
                           rows[2, :] - rows[0, :], rows[7, :])
    chiralities = (1, 1, -1, -1, 1, -1)
    coefficients = {}
    for mass in (0, Rational(1, 5), Rational(-1, 5)):
        kinetic = dirac + mass * eye(8)
        lifted = kinetic + 2 * block.T * block
        inverse = lifted.inv()
        site = 2 * eye(4) - 4 * block * inverse * block.T
        coupling = 2 * probes * inverse * block.T
        assert coupling.T == 2 * site_charge * block * inverse * fine_charge.inv() * probes.T
        contact = probes * inverse * fine_charge.inv() * probes.T
        fine_pf = pfaffian_minors(append_sources(fine_charge * kinetic, probes, zeros(6)))
        site_pf = pfaffian_minors(append_sources(site_charge * site, coupling, contact))
        prefactor = (pfaffian_minors(fine_charge * lifted)(tuple(range(8))) /
                     pfaffian_minors(2 * site_charge)(tuple(range(4))))
        terms = {}
        for degree in range(0, 7, 2):
            for indices in combinations(range(6), degree):
                value = fine_pf(tuple(range(8)) + tuple(8 + i for i in indices))
                reduced = site_pf(tuple(range(4)) + tuple(4 + i for i in indices))
                assert value == prefactor * reduced
                terms[indices] = value
        coefficients[mass] = terms
    assert coefficients[0][(0, 1, 2, 3)] != 0 and coefficients[0][()] == 0
    for indices, value in coefficients[Rational(1, 5)].items():
        parity = (-1)**(len(indices) // 2)
        for i in indices:
            parity *= chiralities[i]
        assert coefficients[Rational(-1, 5)][indices] == parity * value
        if parity == -1:
            assert coefficients[0][indices] == 0


def check_connected_response():
    # Exact mixed logarithmic derivative for two rank-one source variations.
    a, b = symbols("a b")
    propagator = Matrix([[2, 1, -1], [0, 2, 1], [1, 0, 2]]).inv()
    left = Matrix([[1, 0, 1]])
    right = Matrix([[0, 1, 1]])
    first, second = left.T*left, right.T*right
    determinant = (eye(3) + (a*first+b*second)*propagator).det()
    at_origin = {a: 0, b: 0}
    mixed = (determinant.diff(a,b)-determinant.diff(a)*determinant.diff(b)).subs(at_origin)/2
    assert mixed == -(left*propagator*right.T)[0]*(right*propagator*left.T)[0]/2
    assert mixed != 0


def check_probability_bound():
    low, high = Rational(1, 9), 9
    high_probability = Rational(1, 10)
    mean = high_probability*high + (1-high_probability)*low
    assert mean == 1
    total_variation = high_probability*(high/mean-1)
    assert total_variation == Rational(4, 5)
    assert total_variation == (3-Rational(1,3))/(3+Rational(1,3))


def check_saturated_equation_insertion():
    skew = Matrix([[0, 1], [-1, 0]])
    charge = diag(skew, -skew, skew, -skew)
    regular_inverse = kronecker_product(2 * skew, eye(2))
    site = diag(zeros(4), (eye(4) / 2 + regular_inverse).inv())
    kinetic = charge * site
    assert kinetic.rank() == 4 and kinetic.T == -kinetic
    test = eye(8)
    variation = test[:, 4]
    test_columns = [test[:, j] for j in (0, 7, 1, 2, 3)]
    spectators = [(charge * column).T for column in test_columns]
    normalization = pfaffian_minors(2 * charge)(tuple(range(8)))

    def sampled_coefficient(rows):
        row_matrix = Matrix.vstack(*rows)
        contact = -row_matrix * charge.inv() * row_matrix.T / 2
        bordered = append_sources(kinetic, row_matrix, contact)
        return pfaffian_minors(bordered)(tuple(range(bordered.rows))) / normalization

    contacts = [(variation.T * charge * (eye(8) - site / 2) * u)[0] for u in test_columns]
    assert contacts == [0, Rational(4, 17), 0, 0, 0]
    saturated_four = sampled_coefficient(spectators[:1] + spectators[2:])
    saturated_six = sampled_coefficient([variation.T * kinetic] + spectators)
    assert saturated_four == -Rational(1, 68)
    assert saturated_six == -contacts[1] * saturated_four == Rational(1, 289)


if __name__ == "__main__":
    massive = check_majorana_sources(Rational(1, 3))
    massless = check_majorana_sources(0)
    assert massive[0] == ()
    assert massless[0] == (0, 1, 2, 3) and massless[1] != 0
    check_arbitrary_source_rows()
    check_connected_response()
    check_probability_bound()
    check_saturated_equation_insertion()
    print("128 even source minors at each mass agree with the continuum/coarse Schur factorization.")
    print("Four zero modes: first surviving source labels and signed augmented Pfaffian", massless)
    print("Gapped two-source response and sharp two-point total-variation bound 4/5 passed.")
    print("All 32 even subsets of six independent test rows match at masses 0 and +/-1/5, with axial mass parity.")
    print("With four exact zero modes the ordered six-field equation gives -(4/17)*(-1/68) = 1/289.")
