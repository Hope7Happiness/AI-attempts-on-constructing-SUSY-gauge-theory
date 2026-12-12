"""Exact donor spin, equal-time, contact, shell and gauge identities.

Self-contained finite checks for README.md. Requires SymPy.
"""

from itertools import combinations, combinations_with_replacement, product
from collections import Counter

import sympy as s


pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -s.I], [s.I, 0]]),
         s.diag(1, -1)]
spatial = range(3)
axes = range(4)
identity = s.eye(4)
G = [s.kronecker_product(pauli[1], sigma) for sigma in pauli]
G.append(s.kronecker_product(pauli[0], s.eye(2)))
C = s.diag(-s.I * pauli[1], s.I * pauli[1])
R = C * G[3]
planes = list(combinations(axes, 2))
blade = {(p, q): (G[p] * G[q] - G[q] * G[p]) / 2
         for p, q in product(axes, repeat=2)}
counts = Counter()


def check(name, actual, expected):
    diff = actual - expected
    if isinstance(diff, s.MatrixBase):
        diff = diff.applyfunc(s.expand)
        ok = diff == s.zeros(*diff.shape)
    else:
        ok = s.expand(diff) == 0
    if not ok:
        raise AssertionError((name, diff))
    counts[name] += 1


def slash(vector):
    return sum((vector[j] * G[j] for j in axes), s.zeros(4))


def spin_and_jump():
    check("spin", C**2, -identity)
    check("spin", R**2, identity)
    check("spin", R.T, R)
    for i in axes:
        check("spin", G[i].T * C, -C * G[i])
        for j in axes:
            check("spin", G[i] * G[j] + G[j] * G[i],
                  (2 if i == j else 0) * identity)
        if i < 3:
            check("Weyl", s.I * C * G[i] * R, s.diag(-pauli[i].T, pauli[i].T))
            check("electric", G[3] * G[i] * G[3], -G[i])
    for i, j in planes:
        b = blade[i, j]
        check("gluino jump", (C * b * G[3] * 2 * R).T, -2 * b)
        sign = -1 if j == 3 else 1
        check("adjoint", sign * (C * b * G[3]).conjugate() * R,
              R.T * C * b * G[3])
        for mu in axes:
            check("mixed", (C * b * G[mu] + (C * b * G[mu]).T),
                  2 * C * (G[i] * int(j == mu) - G[j] * int(i == mu)))
    for p, q, m, n in product(axes, repeat=4):
        # Cancellation of the two free linearized Ward terms after curl:
        # differentiate the potential/gluino response in the p direction,
        # antisymmetrize p,q and use commuting derivatives m,n.
        def remainder(mu, rho):
            return (-2 * G[rho] * C).T * C * G[mu] - 2 * blade[rho, mu]
        curl = (int(p == m) * remainder(q, n) + int(p == n) * remainder(q, m)
                - int(q == m) * remainder(p, n) - int(q == n) * remainder(p, m))
        check("curl Ward", curl, s.zeros(4))


def currents():
    # Test every unordered pair of real basis 2-forms by polarization.
    for first, second in combinations_with_replacement(planes, 2):
        def form(pair):
            i, j = pair
            return identity[:, i] * identity[:, j].T - identity[:, j] * identity[:, i].T
        f, h = form(first), form(second)
        b, d = blade[first], blade[second]
        stress = f * h.T + h * f.T - s.trace(f * h.T) * identity / 2
        for mu in axes:
            check("bosonic stress", b * G[mu] * d + d * G[mu] * b,
                  2 * slash(stress[mu, :]))
    for i, j in product(axes, repeat=2):
        x, y = identity[:, i], identity[:, j]
        v = [(x.T * C * g * y)[0] for g in G]
        dyad = (x * y.T + y * x.T) * C
        if (i < 2) == (j < 2):
            check("same chirality", s.Matrix(v), s.zeros(4, 1))
        else:
            check("opposite chirality", 2 * dyad, slash(v))
        check("Clifford sum", sum((g * dyad * g for g in G), s.zeros(4)),
              -slash(v))
        for rho in axes:
            lhs = sum((2 * blade[rho, mu] * dyad * G[mu] for mu in axes),
                      s.zeros(4))
            check("off-shell spin", lhs,
                  -4 * v[rho] * identity + 2 * (slash(v) - dyad) * G[rho])
        # Arbitrary three independent spatial derivatives. The temporal
        # derivative follows from the full Euclidean operator Dirac equation.
        for mu, k in product(axes, spatial):
            d = [identity if rho == k else s.zeros(4) for rho in axes]
            d[3] = -G[3] * G[k]
            actual = s.zeros(4)
            for rho, sigma in product((k, 3), axes):
                actual -= d[rho].T * C * G[sigma] * dyad * blade[rho, sigma] * G[mu] / 2
            # Express both sides with the differentiated gluino FIRST.
            target = -(v[k] * identity + v[3] * d[3].T) * C * G[mu]
            check("fermionic stress", actual, target)
            if (i < 2) == (j < 2):
                check("same current", actual, s.zeros(4))


def mode_test():
    for vector in ((1, 0, 0), (0, -1, 0), (3, 4, 0), (1, 2, 2), (-6, 2, -3)):
        p = s.Matrix(vector)
        r = s.sqrt(p.dot(p))
        transverse = s.eye(3) - p * p.T / r**2
        check("gauge", transverse * p, s.zeros(3, 1))
        check("gauge", transverse**2, transverse)
        for sign in (-1, 1):
            derivative = tuple(s.I * x for x in vector) + (sign * r,)
            shell = slash(derivative)
            check("shell", shell**2, s.zeros(4))
            check("rank", shell.rank(), 2)
            # Every Dirac solution lies in the range of this matrix.
            for j in spatial:
                projected = sum((transverse[j, k] * derivative[3] * G[k] * shell
                                 for k in spatial), s.zeros(4))
                check("electric projector", projected,
                      (derivative[3] * G[j] - derivative[j] * G[3]) * shell)
                for rho in axes:
                    lhs = sum((transverse[j, k] *
                               (derivative[rho] * transverse[k, :]
                                - derivative[k] * (transverse[rho, :]
                                                  if rho != 3 else s.zeros(1, 3)))
                               for k in spatial), s.zeros(1, 3))
                    check("translation", lhs, derivative[rho] * transverse[j, :])
            # Free pair term in S4 has zero spatial transfer. Photon and
            # spinor derivatives have opposite spatial, equal time signs.
            photon = tuple(-s.I*x for x in vector) + (sign * r,)
            for k in spatial:
                a = list(transverse[:, k]) + [0]
                f = sum(((photon[i] * a[j] - photon[j] * a[i]) * blade[i, j]
                         for i, j in planes), s.zeros(4))
                check("pair", f * G[3] * shell, s.zeros(4))


if __name__ == "__main__":
    spin_and_jump()
    currents()
    mode_test()
    for label, count in sorted(counts.items()):
        print(label, count)
    print("passed", sum(counts.values()))
