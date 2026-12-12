"""Exact finite checks for the D05 packet. Run from any directory with python3 -I -B."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial

from sympy import expand, symbols


def step(point, direction):
    axis = abs(direction) - 1
    return tuple(coord + ((1 if direction > 0 else -1) if i == axis else 0)
                 for i, coord in enumerate(point))


def edge_pair(x, y):
    return tuple(sorted((x, y)))


def edges(points):
    return frozenset(edge_pair(x, y) for x, y in zip(points, points[1:]))


def clifford_trace(walk):
    """Trace of unnormalized Wilson hops using ordered gamma monomials."""
    coefficients = {0: 1}
    for hop in walk:
        axis = abs(hop) - 1
        result = coefficients.copy()
        for mask, value in coefficients.items():
            # Right multiplication by gamma_axis crosses each higher axis.
            sign = (-1) ** ((mask >> (axis + 1)).bit_count())
            target = mask ^ (1 << axis)
            result[target] = result.get(target, 0) + value * sign * (-1 if hop > 0 else 1)
        coefficients = result
    return 4 * coefficients.get(0, 0)


def closed_paths(site, length):
    directions = (-4, -3, -2, -1, 1, 2, 3, 4)

    def recurse(points, path):
        remaining = length - len(path)
        if sum(abs(a - b) for a, b in zip(points[-1], site)) > remaining:
            return
        if remaining == 0:
            yield path, points
            return
        for direction in directions:
            yield from recurse(points + (step(points[-1], direction),), path + (direction,))

    yield from recurse((site,), ())


def wilson_walks():
    site = (0, 0, 0, 0)
    traces = Counter(clifford_trace(w) for w, _ in closed_paths(site, 4))
    assert traces == {0: 120, -8: 48}
    plaquettes = {edges(vertices) for w, vertices in closed_paths(site, 4) if clifford_trace(w)}
    assert len(plaquettes) == 24
    assert F(1, 2) * 2 * -8 / 2**4 == -F(1, 2)
    print("Wilson four-hop trace counts", dict(sorted(traces.items())), "incident squares", len(plaquettes))

    # p is a spatial square in axes 1,2. x is beyond its top right corner.
    e1, e2 = step(site, 1), step(site, 2)
    corner = step(e1, 2)
    p = edges((site, e1, corner, e2, site))
    x = step(corner, 2)
    # Only a plaquette through x can share the six-cycle edges and cover x.
    squares_at_x = {edges(vertices) for w, vertices in closed_paths(x, 4) if clifford_trace(w)}
    contributing = []
    for w, vertices in closed_paths(x, 6):
        if len(set(vertices[:-1])) != 6:
            assert clifford_trace(w) == 0
            continue
        boundary = edges(vertices)
        for r in squares_at_x:
            # Each link must appear in at least two of the three adjoint words.
            if all(sum(link in loop for loop in (boundary, p, r)) >= 2
                   for link in boundary | p | r):
                contributing.append((w, F(clifford_trace(w), 2**6)))
    assert len(contributing) == 2
    assert [trace for _, trace in contributing] == [F(-1, 2), F(-1, 2)]
    # Haar character convolution contributes 1/dim(adj), beta^2 costs 1/8.
    coefficient = F(1, 2) * sum(t for _, t in contributing) * F(1, 8) * F(1, 3)
    assert coefficient == -F(1, 48)
    print("six-hop orientations", contributing, "mixed Taylor coefficient", coefficient)


def signed_and_frame_controls():
    # Singular first history carries its two-row cofactor.
    w, u, p, q, j, k, a, b = symbols("w u p q j k a b")
    cleared = (w*p + u*q)*(w*a*j + u*b*k) - (w*a*p + u*b*q)*(w*j + u*k)
    assert expand(cleared - w*u*(b-a)*(p*k-q*j)) == 0
    assert cleared.subs({w: 1, u: 1, p: 0, q: 1, a: 0, b: 1, j: 1, k: 0}) == -1

    frames = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
    for r in (F(0), F(1, 7), F(1, 2), F(4, 5)):
        raw = [F(0)] * 3
        composite = F(0)
        for left, right in product(frames, repeat=2):
            c = [2*r*l*t for l, t in zip(left, right)]
            for i in range(3):
                raw[i] += c[i] / 16
            composite += sum(2*v*v for v in c) / 64  # trace^2 gives 1/4
        assert raw == [0]*3 and composite == 6*r*r
    print("singular cofactor identity and 4 x 16 local-frame controls passed")


def mass_grid():
    for degree in range(1, 14):
        leading = F(-3, 7)
        polynomial = lambda x: leading*x**degree + sum((j+1)*x**j for j in range(degree))
        step_size = F(2, 11*degree)
        nodes = [polynomial(F(-1, 13)+k*step_size) for k in range(degree+1)]
        diff = sum((-1)**(degree-k)*comb(degree, k)*value for k, value in enumerate(nodes))
        assert diff == leading*factorial(degree)*step_size**degree
        assert abs(diff) <= 2**degree*max(map(abs, nodes))
    print("denominator-cleared finite difference checked in degrees 1 through 13")


def ising_score():
    nt, gap = 6, 3
    histories = list(product((-1, 1), repeat=nt))

    def thermal_weight(spins, field):
        weight = F(1)
        for i, spin in enumerate(spins):
            weight *= (1+spin*field) * (2 if spin == spins[i-1] else 1)
        return weight

    def cov(field, value):
        weights = [thermal_weight(spins, field) for spins in histories]
        z = sum(weights)
        ex = sum(w*s[0] for w, s in zip(weights, histories))/z
        ey = sum(w*value(s[gap]) for w, s in zip(weights, histories))/z
        exy = sum(w*s[0]*value(s[gap]) for w, s in zip(weights, histories))/z
        return exy-ex*ey

    assert cov(F(0), int) == F(3**(nt-gap)+3**gap, 3**nt+1)
    for root in (F(4), F(4)+F(1, 5184)):
        for t in (root, F(5), F(9)):
            field = 1/(8*t**4)-root/(10*t**5)
            derivative = -(t-root)/(2*t**6)
            assert cov(field, int) > 0
            assert cov(field, lambda spin: derivative*spin/(1+spin*field)) == (
                derivative*cov(field, int)/(1-field**2))
            if t == root:
                assert derivative == 0 and -1/(10*t**2) != 0
    print("six exact local-score Ising controls, including two prescribed zeros")


def axial_controls():
    perms = list(permutations(range(4)))
    def epsilon(p):
        return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
    for normal in ((F(1), F(0), F(0), F(0)), (F(1, 2),)*4, (F(3, 5), F(4, 5), F(0), F(0))):
        assert sum(x*x for x in normal) == 1
        def h(i, j):
            return (-int(i == j)+4*normal[i]*normal[j])/2
        def curvature(i, j, k, l):
            return (-int(j == l)*h(i, k)+int(j == k)*h(i, l)
                    +int(i == l)*h(j, k)-int(i == k)*h(j, l))
        coefficient = F(0)
        for left, right in product(perms, repeat=2):
            i, j, k, l = left
            m, v, s, t = right
            wick = (curvature(i, j, m, v)*curvature(k, l, s, t)
                    +curvature(i, j, s, t)*curvature(k, l, m, v))
            coefficient += 3*epsilon(left)*epsilon(right)*wick / 64**2
        assert coefficient == -F(9, 64)
    eta, qq, qa, aq, aa = symbols("eta qq qa aq aa")
    mixed = 4*qq+qa-eta*(16*qq+4*qa+4*aq+aa)
    assert expand(mixed-(4*(1-4*eta)*qq+(1-4*eta)*qa-4*eta*aq-eta*aa)) == 0
    assert 1280*F(4, 3)**4 < 4096
    assert 625+(4096+F(16, 3))/8 < 1200
    assert F(2400*12, 32**4) < F(1, 8)
    assert 1-2*F(1, 8)-F(1, 8)**2 == F(47, 64)
    target = F(47, 64)*F(9, 16)*F(4, 5)**8
    assert target == F(27072, 390625)
    print("three 24 x 24 Wick sums gave -9/64; formal flat-torus mixed target", target)


if __name__ == "__main__":
    wilson_walks()
    signed_and_frame_controls()
    mass_grid()
    ising_score()
    axial_controls()
