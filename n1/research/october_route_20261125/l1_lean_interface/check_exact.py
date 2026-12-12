"""Exact finite algebra controls for L1. Run with python3 -I -B check_exact.py."""

from fractions import Fraction as Q
from itertools import product


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def main():
    # A rectangle with both cross influences nonzero. The inverse of its
    # comparison matrix is entrywise positive and is attained for same-sign data.
    mu1, mu2, e12, e21 = Q(2), Q(3), Q(1, 2), Q(1, 3)
    determinant = mu1 * mu2 - e12 * e21
    section_lipschitz = e12 / mu1
    reduced_gain = mu2 - e21 * section_lipschitz

    def residual(x, y):
        return mu1 * x - e12 * y - Q(1, 2), mu2 * y - e21 * x + Q(1, 4)

    def section(y):
        return (Q(1, 2) + e12 * y) / mu1

    def solve(u, v):
        # Solve F_1=u, F_2=v on the common trial plane.
        y = (v - Q(1, 4) + e21 * (u + Q(1, 2)) / mu1) / reduced_gain
        return section(y) + u / mu1, y

    root = solve(0, 0)
    assert residual(*root) == (0, 0)
    assert (root, determinant, section_lipschitz, reduced_gain) == (
        (Q(33, 140), Q(-2, 35)), Q(35, 6), Q(1, 4), Q(35, 12)
    )
    assert all(residual(-1, y)[0] <= 0 <= residual(1, y)[0] for y in (-1, 1))
    assert all(residual(x, -1)[1] <= 0 <= residual(x, 1)[1] for x in (-1, 1))
    # The affine face extrema occur at the corners. The following grid checks
    # normalizations and catches implementation errors in both posterior rows.
    trials = [Q(i, 8) for i in range(-8, 9)]
    for x, y in product(trials, repeat=2):
        f, g = residual(x, y)
        assert determinant * abs(x - root[0]) <= mu2 * abs(f) + e12 * abs(g)
        assert determinant * abs(y - root[1]) <= e21 * abs(f) + mu1 * abs(g)
        # Valid signed chart with NEGATIVE delta: the slopes of the true mass
        # and auxiliary row can have opposite signs, even on a regular chart.
        c, tau, d = (1, 0), (g / 2, Q(-2, 3)), (0, 1)
        w, delta, p = det(c, d), det(c, tau), det(tau, d)
        mass, mixing = p / delta, 2 - w / delta
        assert 2 * p / w == g and mass == -3 * g / 4
        assert all(d[i] - 2*tau[i] + mixing*tau[i] + mass*c[i] == 0 for i in (0, 1))
    u, v = Q(1, 17), Q(1, 19)
    moved = solve(u, v)
    assert residual(*moved) == (u, v)
    assert determinant * (moved[0] - root[0]) == mu2 * u + e12 * v
    assert determinant * (moved[1] - root[1]) == e21 * u + mu1 * v
    # Sharp weighted spectral estimate with an unequal weight (rho=1/2).
    rho = Q(1, 2)
    dx, dy = Q(1), Q(1, 2)
    df, dg = 3*dx - 2*dy, 3*dy - dx/2
    kappa = (rho*2 + Q(1, 2)/rho)/2
    gain = 3 - kappa
    assert gain == 2
    assert gain**2 * (rho**2 * dx**2 + dy**2) == rho**2 * df**2 + dg**2 == 2
    # Both orientation-preserving face budgets can be saturated exactly.
    for m, shift in [(Q(-1, 2), Q(3, 16)), (Q(1, 2), Q(-3, 16))]:
        b, cap, size = 2, Q(1, 4), Q(1, 2)
        c, tau, d = (1, 0), (m * Q(3, 8) + shift, Q(3, 8)), (0, 1)
        w, delta, p = det(c, d), det(c, tau), det(tau, d)
        assert abs(w - b * delta) == cap * w
        assert b * abs(p - m * delta) == size * (1 - cap) * w
        assert p == 0 and delta > 0
    # If Delta=0, face brackets and both positive own gains allow a line of roots.
    def borderline(x, y):
        return x - y, y - x

    assert all(borderline(-1, v)[0] <= 0 <= borderline(1, v)[0] for v in trials)
    assert all(borderline(v, -1)[1] <= 0 <= borderline(v, 1)[1] for v in trials)
    assert all(borderline(t, t) == (0, 0) for t in trials)
    assert borderline(0, 1) != (0, 0)
    # P=0 with W≠0 and delta=0 gives no solution of s+A*tau=0.
    c, tau, d = (1, 0), (0, 0), (0, 1)
    assert det(tau, d) == det(c, tau) == 0 and det(c, d) == 1 and d[1] != 0
    print(f"root=({root[0]}, {root[1]}); Delta={determinant}; "
          f"section Lip={section_lipschitz}; reduced gain={reduced_gain}")
    print(f"{len(trials)**2} rational trials; two inverse bounds attained by a positive perturbation")
    print("Sharp weighted posterior, regular negative delta, two saturated face budgets, equality-case and singular-chart controls passed.")


if __name__ == "__main__":
    main()
