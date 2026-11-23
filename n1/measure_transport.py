"""Craig's cylinder with a nontrivial return phase and its quaternionic double."""

from sympy import I, Matrix, cos, diag, exp, eye, integrate, pi, simplify, sin, symbols, trigsimp, zeros


def clean(matrix):
    return matrix.applyfunc(lambda entry: trigsimp(entry.expand()))


if __name__ == "__main__":
    s, t = symbols("s t", real=True)
    frame = Matrix([cos(s / 2), exp(I * t) * sin(s / 2)])
    projector = frame * frame.H
    ds, dt = projector.diff(s), projector.diff(t)
    curvature = trigsimp(simplify(I * (projector * (ds * dt - dt * ds)).trace()))
    assert trigsimp(curvature + sin(s) / 2) == 0
    connection = simplify((frame.H * frame.diff(t))[0])
    kato = dt * projector - projector * dt
    assert clean(kato * frame - frame.diff(t) + connection * frame) == zeros(2, 1)
    phase_from_transport = simplify(exp(-2 * pi * connection.subs(s, pi / 3)))
    phase_from_curvature = simplify(exp(I * 2 * pi * integrate(curvature, (s, 0, pi / 3))))
    assert phase_from_transport == phase_from_curvature == -I

    # The antilinear map is this unitary matrix composed with conjugation.
    pairing = zeros(2).row_join(-eye(2)).col_join(eye(2).row_join(zeros(2)))
    paired = diag(projector, projector.conjugate())
    assert pairing * pairing.conjugate() == -eye(4)
    assert clean(pairing * paired.conjugate() - paired * pairing) == zeros(4)
    assert diag(phase_from_transport, phase_from_transport.conjugate()).det() == 1
    print("Cylinder return = -i by Kato transport and curvature. Paired return determinant = 1.")
