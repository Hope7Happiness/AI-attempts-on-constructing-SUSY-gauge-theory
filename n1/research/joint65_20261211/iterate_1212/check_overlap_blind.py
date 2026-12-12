"""Exact triple transports with each time monomial kept separate."""
from itertools import product
from sympy import eye, Matrix, zeros, sqrt, Rational

count = 0
c = Rational(-1, 2)
for sign in (-1, 1):
    s = sign*sqrt(3)/2
    A = Matrix([[1, 0, 0], [0, c, -s], [0, s, c]])
    B = Matrix([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    assert A*B != B*A
    assert eye(3)+A+A*A == Matrix.diag(3, 0, 0)
    assert eye(3)+B+B*B == Matrix.diag(0, 3, 0)
    for u, v in ((3, 4), (5, 12)):
        d = sqrt(u*u+v*v)
        T = Matrix([[u, -v, 0], [v, u, 0], [0, 0, d]])/d
        blocks = [zeros(3) for _ in range(3)]
        for i, j, k, l in product(range(3), repeat=4):
            blocks[l] += A**i*B**j*eye(3)**k*T**l/9
            count += 1
        assert all(C == zeros(3) for C in blocks)
print(count, "ordered path contributions, 12 vanishing polynomial coefficients")
