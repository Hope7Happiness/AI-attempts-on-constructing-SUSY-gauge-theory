"""Flat gauge copy, shifted gauge ghost and volume-independent curvature bounds."""

from fractions import Fraction

from sympy import I, Matrix, cos, diff, eye, pi, sin, symbols, trigsimp, zeros


def check_flat_copy():
    y, k, h = symbols("y k h", real=True)
    color = eye(3)
    f = Matrix([cos(k*y), sin(k*y), 0])
    a1, a2 = -k*color[:, 2], h*f
    assert diff(a2, y) + a1.cross(a2) == zeros(3, 1)
    assert diff(f, y) + a1.cross(f) == zeros(3, 1)
    assert a2.cross(f) == zeros(3, 1)
    assert 2*sin(4*pi/2)/(4*pi) == 0
    rotation = Matrix([[cos(k*y), -sin(k*y), 0], [sin(k*y), cos(k*y), 0], [0, 0, 1]])
    assert (rotation.T*f).applyfunc(trigsimp) == color[:, 0]


def check_ghost_frame():
    # g=exp(x T1)exp(y T2) at x=y=0. u_i=(partial_i g)g^{-1}.
    u1, u2 = eye(3)[:, 0], eye(3)[:, 1]
    x = symbols("x", real=True)
    u2_at_x = Matrix([0, cos(x), sin(x)])
    d1_u2 = u2_at_x.diff(x).subs(x, 0)
    d2_u1 = zeros(3, 1)
    # Coefficient of xi^1 xi^2 arising in the transformed ghost equation
    # from -[c,c]/2 and -i xi.partial c, with c^g=-i xi.u at c=0.
    commutator_term = -(-I)**2 * u1.cross(u2)
    derivative_term = (-I)**2 * (d1_u2-d2_u1)
    assert commutator_term + derivative_term == zeros(3, 1)


def check_curvature_bounds():
    # pi > 3 and sqrt(6) < 5/2 turn both inequalities into rational bounds.
    F = Fraction(1, 10**6)
    C = Fraction(52, 3)
    scalar_factor = 1 - Fraction(39, 8)*C*F
    gap = scalar_factor**2 / (C*C+Fraction(1, 6)) - 6*F
    assert scalar_factor > 0 and gap > Fraction(1, 500)
    assert scalar_factor - C*Fraction(5, 2000) > Fraction(9, 10)


if __name__ == "__main__":
    check_flat_copy()
    check_ghost_frame()
    check_curvature_bounds()
    print("Flat Fourier color section: fixed average zero, covariant average T1.")
    print("Noncommuting ghost-frame shift and both rational curvature-gap bounds passed.")
