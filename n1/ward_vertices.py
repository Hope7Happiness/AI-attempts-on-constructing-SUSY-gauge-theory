"""Exact spinor and vertex checks for the four-dimensional SU(2) calculation."""

from itertools import combinations, permutations, product

from sympy import I, Matrix, Rational, diag, eye, kronecker_product, simplify, sqrt, symbols, zeros
from sympy.physics.matrices import msigma


identity = eye(4)
gamma = tuple(kronecker_product(msigma(2), msigma(j)) for j in (1, 2, 3))
gamma += (kronecker_product(msigma(1), eye(2)),)
charge = gamma[1] * gamma[3]
gamma5 = gamma[0] * gamma[1] * gamma[2] * gamma[3]


def slash(components):
    return sum((g * value for g, value in zip(gamma, components)), zeros(4))


def reduced(matrix):
    return matrix.applyfunc(simplify)


def bilinear(left, matrix, right):
    return (left.T * matrix * right)[0]


class Momentum:
    """All continued symbols use opposite momentum, including at complex k."""

    def __init__(self, phases, omega=None):
        self.forward = Matrix(phases)
        self.backward = self.forward.applyfunc(lambda z: simplify(1 / z))
        self.q = self.forward - Matrix.ones(4, 1)
        self.q_minus = self.backward - Matrix.ones(4, 1)
        self.sine = reduced((self.forward - self.backward) / (2 * I))
        shifts = reduced(Matrix.ones(4, 1) - (self.forward + self.backward) / 2)
        self.mass = sum(shifts) - 1
        squared = simplify(self.mass**2 + self.sine.dot(self.sine))
        self.omega = sqrt(squared) if omega is None else omega
        assert simplify(self.omega**2 - squared) == 0
        self.x = self.mass * identity + I * slash(self.sine)
        self.x_dagger = self.mass * identity - I * slash(self.sine)
        self.dirac = reduced(identity + self.x / self.omega)
        self.f = diag(*[
            simplify((1 + (sum(shifts) - shift) / (self.omega + 1)) / self.omega)
            for shift in shifts
        ])

    def opposite(self):
        return Momentum(self.backward, self.omega)

    def b(self, axis):
        return reduced(
            self.q_minus[axis] * identity / 2
            + (1 + self.backward[axis]) * gamma[axis] / (2 * self.omega * self.f[axis, axis])
        )


def check_quadratic_ward(momentum):
    m = momentum
    opposite = m.opposite()
    assert reduced((charge * m.dirac).T + charge * opposite.dirac) == zeros(4)
    k = simplify((m.q_minus.T * m.f * m.q)[0])
    assert simplify(k - 2 * (1 + m.mass / m.omega)) == 0
    assert reduced(m.dirac * opposite.dirac - k * identity) == zeros(4)
    hessian = k * m.f - m.f * m.q * m.q_minus.T * m.f
    assert reduced(hessian * m.q) == zeros(4, 1)
    b = [m.b(j) for j in range(4)]
    r = [m.f[j, j] * (opposite.dirac * b[j] - m.q_minus[j] * identity) for j in range(4)]
    assert reduced(sum((b[j] * m.f[j, j] * m.q[j] for j in range(4)), zeros(4)) - m.dirac) == zeros(4)
    assert reduced(sum((r[j] * m.q[j] for j in range(4)), zeros(4))) == zeros(4)
    for j in range(4):
        boson = sum((b[i] * hessian[i, j] for i in range(4)), zeros(4))
        assert reduced(m.dirac * r[j] - boson) == zeros(4)


def check_wilson_shell():
    # cos(t)=4/5, cosh(E)=6/5. Check both analytically continued energy sheets.
    for sign in (-1, 1):
        m = Momentum([(4 + 3 * I) / 5, 1, 1, (6 + sign * sqrt(11)) / 5])
        assert simplify(m.mass + 1) == 0 and simplify(m.omega**2) == Rational(23, 25)
        hessian = m.q_minus.dot(m.q) * identity - m.q * m.q_minus.T
        assert reduced(hessian[:, 1]) == zeros(4, 1)
        assert simplify(m.dirac.det() - 4 * (1 - 5 / sqrt(23))**2) == 0
    assert (gamma[0] * gamma[1]).det() == 1


def link_vertex(outgoing, incoming, axis):
    """Differentiate X (X^dagger X)^(-1/2) using the scalar divided difference."""
    x1 = (
        (gamma[axis] - identity) * incoming.forward[axis]
        + (gamma[axis] + identity) * outgoing.backward[axis]
    ) / 2
    x1_dagger = gamma5 * x1 * gamma5
    squared1 = x1_dagger * incoming.x + outgoing.x_dagger * x1
    denominator = outgoing.omega * incoming.omega * (outgoing.omega + incoming.omega)
    return reduced(x1 / incoming.omega - outgoing.x * squared1 / denominator)


def cubic_by_leg(spinors, variation, vertices):
    contributions = [0, 0, 0]
    for left, right, varied in permutations(range(3)):
        # Color antisymmetry and ordered Grassmann coefficients give one common
        # sign. Both orderings are retained with the Majorana factor one half.
        value = sum(
            variation[varied][j] * bilinear(spinors[left], charge * vertex, spinors[right])
            for j, vertex in enumerate(vertices[left, right])
        )
        contributions[varied] += simplify(value) / 2
    return contributions


def check_physical_commutator(m, u, v):
    opposite = m.opposite()
    b_minus = [opposite.b(j) for j in range(4)]
    r = [reduced(m.f[j, j] * (opposite.dirac * m.b(j) - m.q_minus[j] * identity)) for j in range(4)]

    def link_change(fermion, parameter):
        return reduced(Matrix([bilinear(fermion, charge * entry, parameter) for entry in b_minus]))

    def fermion_change(polarization, parameter):
        return reduced(sum((entry * parameter * component for entry, component in zip(r, polarization)), zeros(4, 1)))

    first, second = identity[:, 0], identity[:, 2]
    translation = I * (m.omega + 1) * bilinear(second, charge * slash(m.sine), first) / m.omega**2
    assert simplify(translation) != 0
    for polarization in (identity[:, 1], identity[:, 2]):
        commutator = link_change(fermion_change(polarization, first), second)
        commutator += link_change(fermion_change(polarization, second), first)
        excess = commutator - translation * polarization
        assert reduced(excess * m.q[0] - m.q * excess[0]) == zeros(4, 1)
    for fermion in (u, v):
        commutator = fermion_change(link_change(fermion, first), second)
        commutator += fermion_change(link_change(fermion, second), first)
        assert reduced(commutator - translation * fermion) == zeros(4, 1)


def check_three_gluinos():
    # cos(t)=1/5, cosh(E)=7/5, sin(t)=sinh(E)=2 sqrt(6)/5.
    p = Momentum([(1 + 2 * I * sqrt(6)) / 5, 1, 1, (7 - 2 * sqrt(6)) / 5])
    momenta = [p, p.opposite(), Momentum([1, 1, 1, 1])]
    u = Matrix([1, -1, 0, 0])
    v = Matrix([0, 0, 1, 1])
    spinors = [u, v, u]
    assert p.omega == Rational(3, 5)
    assert all(reduced(m.dirac * s) == zeros(4, 1) for m, s in zip(momenta, spinors))
    vector = Matrix([bilinear(u, charge * g, v) for g in gamma])
    assert vector == Matrix([2 * I, 0, 0, -2])
    assert gamma5 * u == u and gamma5 * v == -v
    for axis in range(4):
        for degree in (1, 3):
            for indices in combinations(range(4), degree):
                if any((i in indices) != (i == axis) for i in (1, 2)):
                    continue
                monomial = eye(4)
                for i in indices:
                    monomial *= gamma[i]
                assert bilinear(u, charge * monomial, v) == bilinear(v, charge * monomial, u)
    check_physical_commutator(p, u, v)
    # Entries are the gauge variations with the common minus sign stripped.
    variation = [
        reduced(Matrix([bilinear(s, charge * m.opposite().b(j), v) for j in range(4)]))
        for m, s in zip(momenta, spinors)
    ]
    assert reduced(variation[0] * p.q[0] - p.q * variation[0][0]) == zeros(4, 1)
    assert variation[1] == zeros(4, 1) and variation[2] == vector
    vertices = {}
    for left, right, varied in permutations(range(3)):
        outgoing, incoming = momenta[left].opposite(), momenta[right]
        vertex = [link_vertex(outgoing, incoming, j) for j in range(4)]
        vertices[left, right] = vertex
        longitudinal = sum((momenta[varied].q[j] * vertex[j] for j in range(4)), zeros(4))
        assert reduced(longitudinal - outgoing.dirac + incoming.dirac) == zeros(4)
    by_varied_leg = cubic_by_leg(spinors, variation, vertices)
    assert by_varied_leg == [0, 0, 8]

    # Allow independent vector variations at +p and -p for each spinor.
    arbitrary = {
        (leg, spin): Matrix(symbols(f"a_{leg}_{spin}_0:4"))
        for leg in (0, 1) for spin in ("u", "v")
    }
    arbitrary[2, "u"] = vector
    arbitrary[2, "v"] = Matrix([bilinear(v, charge * g, v) for g in gamma])
    residuals = []
    for tags in (("u", "v", "u"), ("v", "u", "u"), ("u", "u", "v")):
        fields = [u if tag == "u" else v for tag in tags]
        responses = [arbitrary[leg, tag] for leg, tag in enumerate(tags)]
        residuals.append(sum(cubic_by_leg(fields, responses, vertices)))
    assert simplify(residuals[0] + residuals[1] - residuals[2]) == 16
    return by_varied_leg


def check_spin_algebra():
    for i, j in product(range(4), repeat=2):
        assert gamma[i] * gamma[j] + gamma[j] * gamma[i] == 2 * int(i == j) * identity
    assert charge.T == -charge and all((charge * g).T == charge * g for g in gamma)
    pairing = (charge * gamma5).inv()
    assert pairing * pairing.conjugate() == -identity
    assert all(pairing * g.conjugate() == g * pairing for g in (*gamma, gamma5))
    # The polarized four-spinor Fierz identity used for on-shell closure.
    matrices = [charge * g for g in gamma]
    for i, j, k, l in product(range(4), repeat=4):
        assert sum(
            g[i, j] * g[k, l] + g[j, k] * g[i, l] + g[k, i] * g[j, l]
            for g in matrices
        ) == 0


if __name__ == "__main__":
    check_spin_algebra()
    check_wilson_shell()
    angles = (1, 4, Rational(4, 3), Rational(2, 5))
    generic = Momentum([(1 + I * t) / (1 - I * t) for t in angles])
    assert generic.omega == Rational(19, 5)
    for point in (generic, Momentum([1, 1, 1, 1]), Momentum([-1, -1, -1, -1])):
        check_quadratic_ward(point)
    contributions = check_three_gluinos()
    print("Both Wilson energy sheets, Majorana transpose, free Ward matrices and Fierz identity passed.")
    print(f"Cubic coefficient by varied gluino leg at cos(t)=1/5: {contributions}; total = {sum(contributions)}")
    print("Three polarizations cancel 16 arbitrary hard-leg variations. Residual = 16.")
