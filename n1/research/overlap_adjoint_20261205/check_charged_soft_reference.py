"""Exact finite Wilson-plane identities at a neutral quartet and charged kernel."""

from sympy import Matrix, Rational, diag, eye, zeros


def rotation(n, first, second, size):
    t = Rational(1, n)
    cosine = (1-t*t)/(1+t*t)
    sine = 2*t/(1+t*t)
    result = eye(size)
    result[first, first] = result[second, second] = cosine
    result[first, second] = -sine
    result[second, first] = sine
    return result


def check(n):
    # Each real slot denotes a quaternionic line with scalar entries.
    # The complex realization duplicates each slot.
    chirality = diag(1, 1, 1, -1, -1, -1)
    low = diag(1, 0, 0, 1, 0, 0)
    rotate = rotation(n, 0, 3, 6)
    neutral_sign = chirality*(eye(6)-2*low)
    opened = (eye(6)+chirality*rotate*neutral_sign*rotate.T)/2
    sine = rotate[3, 0]
    assert opened.T*opened == eye(6)-low+sine**2*low
    assert opened.det() == sine**2

    # The comparison outgoing sign has one positive quaternionic line.
    # Its protected chiral kernel is a tilted two-line positive space.
    tilt = rotation(n, 0, 1, 6)
    positive = tilt[:, 0]
    comparison_sign = 2*positive*positive.T-eye(6)
    sign = rotate.T*comparison_sign*rotate
    assert (chirality-comparison_sign).trace() == (chirality-sign).trace() == 4
    original = (eye(6)+chirality*sign)/2
    comparison = (eye(6)+chirality*comparison_sign)/2
    vectors = Matrix.hstack(tilt[:, 1], tilt[:, 2])
    assert comparison*vectors == zeros(6, 2) and comparison.rank() == 4
    assert (low*vectors).norm() <= 2*Rational(1, n)

    residual = (sign+chirality)*vectors
    assert residual == (sign*(eye(6)-rotate.T)+(eye(6)-rotate.T)*chirality)*vectors
    assert 0 < (original*vectors).norm()**2 <= 64*Rational(1, n)**4
    assert (vectors.T*original*vectors).norm()**2 <= 64*Rational(1, n)**6


if __name__ == "__main__":
    for side in (32, 96, 288, 864):
        check(side)
    print("PASS: four rational plane rotations, neutral factors, preserved index 4,"
          " charged residuals and compressed residual bounds")
