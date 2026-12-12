"""Exact ordinary-source inertia and Majorana-contact checks, input main
10bebce298e8d4219bc5663cfe6f1527d05df9b0. Run with Python and SymPy.
"""
from fractions import Fraction

import sympy as sp


def inertia(matrix):
    """Negative and zero indices of a real rational symmetric form."""
    assert matrix == matrix.T
    rows = {i: {} for i in range(matrix.rows)}
    for (i, j), value in matrix.todok().items():
        rows[i][j] = Fraction(value)

    def put(i, j, value):
        if value:
            rows[i][j] = rows[j][i] = value
        else:
            rows[i].pop(j, None)
            rows[j].pop(i, None)

    negative = zero = 0
    while rows:
        candidates = [i for i in rows if rows[i].get(i)]
        if not candidates:
            nonzero = next(((i, j) for i, row in rows.items() for j in row), None)
            if nonzero is None:
                zero += len(rows)
                break
            # In a zero-diagonal residual replace e_i by e_i+e_j.
            i, j = nonzero
            put(i, i, 2 * rows[i][j])
            for k in (set(rows[i]) | set(rows[j])) - {i}:
                put(i, k, rows[i].get(k, 0) + rows[j].get(k, 0))
            candidates = [i]
        pivot = min(candidates, key=lambda i: len(rows[i]))
        diagonal = rows[pivot][pivot]
        negative += int(diagonal < 0)
        neighbors = [i for i in rows[pivot] if i != pivot]
        for position, i in enumerate(neighbors):
            for j in neighbors[position:]:
                correction = rows[i][pivot] * rows[pivot][j] / diagonal
                put(i, j, rows[i].get(j, 0) - correction)
        for i in neighbors:
            rows[i].pop(pivot)
        del rows[pivot]
    return negative, zero


def pfaffian(matrix):
    """Ordered exact skew elimination, including the permutation sign."""
    assert matrix == -matrix.T and matrix.rows % 2 == 0
    matrix = matrix.as_mutable()
    result = sp.Integer(1)
    while matrix.rows:
        index = next((j for j in range(1, matrix.rows) if matrix[0, j]), None)
        if index is None:
            return sp.Integer(0)
        if index != 1:
            matrix.row_swap(1, index)
            matrix.col_swap(1, index)
            result = -result
        pivot = matrix[0, 1]
        result *= pivot
        first = matrix[0, 2:]
        second = matrix[1, 2:]
        matrix = matrix[2:, 2:] + (second.T * first - first.T * second) / pivot
    return result


def columns(vectors, rows):
    return sp.Matrix.hstack(*vectors) if vectors else sp.zeros(rows, 0)


def projection(basis):
    if basis.cols == 0:
        return sp.zeros(basis.rows)
    return basis * (basis.T * basis).inv() * basis.T


def rational_fixture(name, zero_orbitals, row):
    half_turn = sp.Matrix([[0, 1], [-1, 0]])
    gamma_time = sp.Matrix.vstack(sp.zeros(2).row_join(sp.eye(2)),
                                  sp.eye(2).row_join(sp.zeros(2)))
    chirality = sp.kronecker_product(sp.diag(1, 1, -1, -1), sp.eye(5))
    charge = sp.kronecker_product(sp.diag(-half_turn, half_turn), sp.eye(5))
    rotation = sp.zeros(5)
    for left, right, strength in ((0, 1, 2), (2, 3, 4)):
        if left not in zero_orbitals and right not in zero_orbitals:
            rotation[left, right], rotation[right, left] = strength, -strength
    active = sp.diag(*(int(i not in zero_orbitals) for i in range(5)))
    fine = (sp.eye(20) + sp.kronecker_product(gamma_time, rotation)).inv()
    fine *= sp.kronecker_product(sp.eye(4), active)
    q = sp.kronecker_product(sp.eye(4), row)
    assert q * q.T == sp.eye(q.rows)
    assert fine.T * charge == charge * fine
    assert fine.T == chirality * fine * chirality
    assert fine + fine.T == 2 * fine.T * fine
    return name, fine, chirality, charge, q


def check_fixture(fixture, width, expected_nullities):
    name, fine, chirality, charge, q = fixture
    p = q.T * q
    hermitian = width * chirality * fine
    kernel = columns(hermitian.nullspace(), fine.rows)
    null_projection = projection(kernel)
    inverse_on_range = (hermitian + null_projection).inv() - null_projection
    assert hermitian * inverse_on_range == sp.eye(fine.rows) - null_projection
    visible = q * kernel
    rest = columns(visible.T.nullspace(), q.rows)
    gram = rest.T * rest
    compressed_form = rest.T * q * inverse_on_range * q.T * rest
    assert (kernel.cols, visible.rank()) == expected_nullities

    tested = 0
    for t in map(sp.Rational, ('1/17', '1/2', '1', '9/5', '13/4', '11', '31')):
        below, zero_minus = inertia(compressed_form + gram / t)
        above, zero_plus = inertia(gram / t - compressed_form)
        if zero_plus or zero_minus:
            continue
        minus, null_minus = inertia(hermitian - t * p)
        plus, null_plus = inertia(hermitian + t * p)
        assert null_minus == null_plus == kernel.cols - visible.rank()
        assert minus - plus == visible.rank() + below + above, (name, width, t)
        tested += 1

    contact = sp.Rational(width - 1, 2 * width)
    offset = contact**2 + 2 * contact / width
    actual = contact**(q.rows // 2) * pfaffian(charge * (fine + p / (width * contact)))
    actual /= pfaffian(charge)
    if visible.rank() < kernel.cols:
        assert actual == 0
    else:
        # Positive-spectrum product and kernel Gram use arbitrary basis columns.
        hard_fourth = (fine.T * fine + null_projection).det()
        kernel_gram = (visible.T * visible).det() / (kernel.T * kernel).det()
        rest_operator = gram.inv() * compressed_form
        source_fourth = hard_fourth * kernel_gram**2 / width**(2 * kernel.cols)
        source_fourth *= (offset * sp.eye(rest.cols) + rest_operator**2).det()
        assert actual > 0 and actual**4 == source_fourth, (name, width)
        if kernel.cols == 0:
            vacuum = pfaffian(charge * fine) / pfaffian(charge)
            assert vacuum > 0 and vacuum**4 == hard_fourth
    return tested


def check_free_thermal_sector():
    """Complete zero-spatial-momentum sector of the identity-link 96^4 regulator."""
    width, time = 3, 96
    coarse = time // width
    shift = sp.MutableSparseMatrix(time, time, {})
    for j in range(time):
        shift[j, (j + 1) % time] = -1 if j == time - 1 else 1
    # Diagonalize gamma_4; chirality interchanges its two directions.
    # Interleaving time and spin makes the two-component real pencil sparse.
    a = sp.MutableSparseMatrix(2 * time, 2 * time, {})
    p = sp.MutableSparseMatrix(2 * time, 2 * time, {})
    for (i, j), entry in (sp.eye(time) - shift).todok().items():
        a[2*i, 2*j+1] = a[2*j+1, 2*i] = sp.Rational(width, 2) * entry
    for start in range(0, time, width):
        for i in range(start, start + width):
            for j in range(start, start + width):
                for spin in range(2):
                    p[2*i+spin, 2*j+spin] = sp.Rational(1, width)
    # At coarse temporal momentum q=(2j+1)pi/32, the exact time aliases
    # give Q (D^-1-1) Q^*/b = -i gamma_4 cot(q/2). Thus B^2 is scalar
    # b^-2 + (1+cos q)/(1-cos q). Each root of T_16 occurs twice.
    x = sp.symbols('x')
    cosines = sp.Poly(sp.chebyshevt(coarse // 2, x), x)
    observed = []
    for t in map(sp.Rational, ('1/64', '1/8', '1/3', '3/4', '3/2', '5/2', '4')):
        threshold = 1/t**2 - sp.Rational(1, width**2)
        boundary = (threshold - 1) / (threshold + 1)
        assert cosines.eval(boundary) != 0
        roots_above = cosines.count_roots(max(-1, boundary), 1)
        minus, null_minus = inertia(a - t*p)
        plus, null_plus = inertia(a + t*p)
        assert null_minus == null_plus == 0
        assert minus - plus == 4 * roots_above
        observed.append(minus - plus)
    # Full physical source on this Fourier sector. Each gamma_4 polarization
    # has the transpose of the other real time matrix. The two spin copies
    # and three colors give the sixth power after Majorana square rooting.
    # The positive branch is fixed continuously by the thermal vacuum.
    contact = sp.Rational(width - 1, 2 * width)
    offset = contact**2 + 2 * contact / width
    time_matrix = (sp.eye(time) - shift) / 2
    time_projection = p[::2, ::2]
    shifted = time_matrix + time_projection / (width * contact)
    vacuum_time_determinant = 2**(1 - sp.Integer(time))  # det(1-T)=2.
    time_ratio = shifted.det(method='domain-ge') / vacuum_time_determinant
    assert time_ratio > 0
    # The characteristic roots of T_16 are the distinct cosines, each
    # appearing twice in the coarse grid. Resultants evaluate their product.
    scalar = offset + sp.Rational(1, width**2)
    numerator = sp.resultant(cosines.as_expr(), (scalar + 1) + (1 - scalar)*x, x)
    denominator = sp.resultant(cosines.as_expr(), 1 - x, x)
    assert (contact**coarse * time_ratio)**6 == (numerator / denominator)**6
    return [6 * count for count in observed]


def main():
    if not __debug__:
        raise RuntimeError("Run this exact checker with assertions enabled.")
    vector = sp.Matrix([1, 2, 2, 1, 1])
    frame = sp.eye(5) - 2 * vector * vector.T / vector.dot(vector)
    partial = sp.eye(5)[[0, 1, 3], :]
    partial[2, 3], partial[2, 4] = sp.Rational(3, 5), sp.Rational(4, 5)
    cases = [
        (rational_fixture('invertible', (), frame[:3, :]), (0, 0)),
        (rational_fixture('all detected', (4,), frame[:3, :]), (4, 4)),
        (rational_fixture('partly detected', (3, 4), partial), (8, 4)),
        (rational_fixture('all invisible', (4,), sp.eye(5)[:3, :]), (4, 0)),
    ]
    total = sum(check_fixture(case, b, dims) for case, dims in cases for b in (3, 9))
    print(f'{total} nonthreshold rational inertia comparisons; 8 oriented top comparisons.')
    print('Original free N=96 thermal sector, signed counts:', check_free_thermal_sector())
    print('Original free temporal-sector Majorana source/contact product passed.')


if __name__ == '__main__':
    main()
