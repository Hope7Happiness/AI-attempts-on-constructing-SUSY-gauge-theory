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


if __name__ == "__main__":
    massive = check_majorana_sources(Rational(1, 3))
    massless = check_majorana_sources(0)
    assert massive[0] == ()
    assert massless[0] == (0, 1, 2, 3) and massless[1] != 0
    check_connected_response()
    check_probability_bound()
    print("128 even source minors at each mass agree with the continuum/coarse Schur factorization.")
    print("Four zero modes: first surviving source labels and signed augmented Pfaffian", massless)
    print("Gapped two-source response and sharp two-point total-variation bound 4/5 passed.")
