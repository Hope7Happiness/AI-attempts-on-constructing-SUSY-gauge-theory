"""Exact scalar blocking, Maxwell and Majorana identities for the mixed Ward proof."""

from itertools import product

from sympy import I, Matrix, Rational, cos, diff, eye, factor, kronecker_product, sin, symbols, trigsimp, zeros
from sympy.physics.matrices import msigma


identity = eye(4)
axes = [identity[:, j] for j in range(4)]
gamma = tuple(kronecker_product(msigma(2), msigma(j)) for j in (1, 2, 3))
gamma += (kronecker_product(msigma(1), eye(2)),)
charge = gamma[1] * gamma[3]


def slash(vector):
    return sum((g * x for g, x in zip(gamma, vector)), zeros(4))


def check_published_block():
    t = symbols("t", real=True)
    shift_squared = 4 * sin(t / 2)**2
    images_fourth = diff(1 / shift_squared, t, 2) / 6
    assert trigsimp(images_fourth - (2 + cos(t)) / (48 * sin(t / 2)**4)) == 0
    assert trigsimp(shift_squared * images_fourth + Rational(1, 6) - 1 / shift_squared) == 0
    x, y = symbols("x y")
    curvature = (1 - x/6) * (1 - y/6) + (x + y)/6 - x*y/36
    assert curvature.expand() == 1


def check_filter_and_free_ward():
    z, cell, regular, image = symbols("z cell regular image")
    denominator = cell**2 + z * regular
    b0 = cell**2 / denominator
    bi = image * z / denominator

    def weight(b):
        return 3*b**2 - 2*b**3

    assert factor((1 - weight(b0))/z**2 - regular**2*(3*cell**2 + z*regular)/denominator**3) == 0
    assert factor(weight(bi)/z**2 - image**2*(3*denominator - 2*image*z)/denominator**3) == 0
    k, a = Matrix(symbols("k0:4")), Matrix(symbols("a0:4"))
    z = k.dot(k)
    transverse = z * identity - k * k.T
    assert (transverse**2 - z * transverse).expand() == zeros(4)
    assert (transverse * k).expand() == zeros(4, 1)
    regular_spin = slash(k) * slash(a) - k.dot(a) * identity
    assert (slash(k) * slash(transverse * a) - z * regular_spin).expand() == zeros(4)


def mixed_coefficients(r, s, a, b):
    """Three spin matrices before contraction by the common row w^T C and column xi."""
    h = -r - s
    # Polarize (d a, [a,a])/2, using the alternating adjoint color factor.
    current = (r - h).dot(b)*a + (h - s).dot(a)*b + a.dot(b)*(s - r)
    gauge_cubic = -I * slash(current)
    gluino_from_a = -I * (slash(r) * slash(a) - r.dot(a) * identity)
    gluino_from_b = -I * (slash(s) * slash(b) - s.dot(b) * identity)
    gluino_cubic = slash(a) * gluino_from_b - slash(b) * gluino_from_a
    gluino_nonlinear = -(slash(a)*slash(b) - slash(b)*slash(a)) / 2
    gluino_quadratic = I * slash(r + s) * gluino_nonlinear
    return gauge_cubic, gluino_cubic, gluino_quadratic


def project(matrices, fermion, parameter):
    return tuple((fermion.T * charge * m * parameter)[0].expand() for m in matrices)


def check_mixed_identity():
    # Linear in (r,s), bilinear in (a,b). Each equality tests all 16 spin entries.
    zero = zeros(4, 1)
    for direction, a, b in product(axes, repeat=3):
        for r, s in ((direction, zero), (zero, direction)):
            assert sum(mixed_coefficients(r, s, a, b), zeros(4)) == zeros(4)
    r, s = Matrix([1, I, 0, 0]), Matrix([0, 0, 1, I])
    a, b, w, parameter = axes[2], axes[0], Matrix([-1, 1, 0, 0]), axes[3]
    assert r.dot(r) == s.dot(s) == (r + s).dot(r + s) == 0
    assert r.dot(a) == s.dot(b) == 0 and slash(-r - s) * w == zero
    on_shell = project(mixed_coefficients(r, s, a, b), w, parameter)
    assert on_shell == (4, -4, 0)
    args = [Matrix(v) for v in ((1, 2, 3, -1), (-2, 1, 1, 0), (0, 1, 2, 3), (1, 0, -1, 2))]
    off_shell = project(mixed_coefficients(*args), Matrix([2, 1, 0, 3]), Matrix([1, 3, -2, 2]))
    assert off_shell == (440 - 564*I, -240 + 250*I, -200 + 314*I)
    return on_shell, off_shell


if __name__ == "__main__":
    check_published_block()
    check_filter_and_free_ward()
    on_shell, off_shell = check_mixed_identity()
    print("Published single-plaquette kernel = 1. Both image zeros and the Maxwell pole division passed.")
    print("Mixed continuum coefficients: 128 momentum and polarization choices, all 16 spin entries passed.")
    print(f"Noncollinear on-shell contributions = {on_shell}. Off-shell contributions = {off_shell}.")
