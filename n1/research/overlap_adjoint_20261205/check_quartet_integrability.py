"""Exact normal ranks of quaternionic rank strata and the quartet Schur factors."""

from sympy import I, Matrix, Rational, diag, eye, zeros


UNITS = (
    eye(2),
    diag(I, -I),
    Matrix([[0, 1], [-1, 0]]),
    Matrix([[0, I], [I, 0]]),
)


def entry_basis(rows, columns):
    for row in range(rows):
        for column in range(columns):
            for unit in UNITS:
                element = zeros(2 * rows, 2 * columns)
                element[2*row:2*row+2, 2*column:2*column+2] = unit
                yield element


def real_coordinates(matrix):
    result = []
    for row in range(0, matrix.rows, 2):
        for column in range(0, matrix.cols, 2):
            for value in (matrix[row, column], matrix[row, column+1]):
                result.extend(value.as_real_imag())
    return Matrix(result)


def rank_codimension(q, h, k):
    degree = q-k
    rows = q+h
    if degree == 0:
        return 4*rows*q
    left = eye(2*rows)[:, :2*degree]
    right = eye(2*q)[:2*degree, :]
    for row in range(degree, rows):
        left[2*row:2*row+2, :2] = UNITS[2] + row*UNITS[3]
    for col in range(degree, q):
        right[:2, 2*col:2*col+2] = UNITS[1] - col*UNITS[2]
    tangent = [real_coordinates(v*right) for v in entry_basis(rows, degree)]
    tangent += [real_coordinates(left*v) for v in entry_basis(degree, q)]
    return 4*rows*q-Matrix.hstack(*tangent).rank()


def circle_block(x):
    cosine = (1-x*x)/(1+x*x)
    sine = 2*x/(1+x*x)
    rotation = Matrix([[cosine, sine], [-sine, cosine]])
    return (eye(2)-rotation)/2


def shell_check(N, low_value):
    low = circle_block(low_value)
    hard = circle_block(Rational(7, N))
    small_rows = diag(Rational(3, 5), Rational(4, 5))
    hard_rows = diag(Rational(4, 5), -Rational(3, 5))
    rows = small_rows.row_join(hard_rows)
    assert rows*rows.T == eye(2)
    assert hard.inv() + hard.inv().T == 2*eye(2)
    strength = Rational(64, N-32)
    terminal = eye(2) + strength*hard_rows*hard.inv()*hard_rows.T
    schur = low + strength*small_rows.T*terminal.inv()*small_rows
    full = diag(low, hard) + strength*rows.T*rows
    assert full.det() == hard.det()*terminal.det()*schur.det() > 0
    if low_value == 0:
        assert diag(low, hard).det() == 0


if __name__ == "__main__":
    strata = [(1, 0, 1), (2, 0, 1), (2, 0, 2), (2, 2, 1), (3, 2, 2)]
    for q, h, k in strata:
        assert rank_codimension(q, h, k) == 4*k*(h+k)
    for N in (96, 288, 864):
        for numerator in (0, 1, 2):
            shell_check(N, Rational(numerator, 5*N))
    print("PASS: five quaternionic normal ranks and nine exact circle-block Schur determinants")
