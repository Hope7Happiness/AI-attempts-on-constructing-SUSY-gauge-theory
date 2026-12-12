"""Exact compact geometry, spin contacts and Fourier-symbol checks.

Run with python3 -I -B check_ward.py. Requires SymPy.
No Haar integral, asymptotic estimate, or operator claim is tested by this file.
"""

from collections import Counter
from itertools import combinations, product
import sympy as s


counts = Counter()


def check(group, statement):
    if not statement:
        raise AssertionError((group, counts[group]))
    counts[group] += 1


def quaternion(a):
    a = s.Matrix(a)
    return (1 - a.dot(a)) / (1 + a.dot(a)), 2 * a / (1 + a.dot(a))


def multiply(x, y):
    a, v = x
    b, w = y
    return a * b - v.dot(w), a * w + b * v + v.cross(w)


def group_identities():
    for x, y in product(((1, 2, 3), (0, 0, 0), (-4, 2, 5), (3, 0, 0),
                         (1, 7, -3)), repeat=2):
        a, u = quaternion(x)
        b, v = quaternion(y)
        ab = multiply((a, u), (b, v))
        ba = multiply((b, v), (a, u))
        commutator = multiply(ab, (ba[0], -ba[1]))
        check("quaternion commutator", ab[1] - ba[1] == 2 * u.cross(v))
        check("quaternion commutator", 2 * (2 - 2 * commutator[0])
              == 8 * u.cross(v).dot(u.cross(v)))


def constant_chart():
    r, g = s.symbols("r g", positive=True)
    ex, ey, n = [s.eye(3)[:, j] for j in range(3)]
    for m in range(4):
        others = [j for j in range(4) if j != m]
        t = [s.Rational(j + 1, 9) for j in range(4)]
        t[m] = s.Integer(1)
        w = [s.Matrix([1 + i, i - 2, 0]) for i in range(4)]
        w[m] = s.zeros(3, 1)
        h = [r * t[i] * n + g / r * w[i] for i in range(4)]
        # At n=e3 the two tangent directions have derivatives e1,e2.
        # The moving e1,e2 frame has corresponding derivatives -e3,0 and 0,-e3.
        jac = s.zeros(12)
        for i in range(4):
            rows = slice(3 * i, 3 * i + 3)
            jac[rows, 0] = t[i] * n - g / r**2 * w[i]
            jac[rows, 1] = r * t[i] * ex - (g / r) * w[i][0] * n
            jac[rows, 2] = r * t[i] * ey - (g / r) * w[i][1] * n
            if i != m:
                col = 3 + 3 * others.index(i)
                jac[rows, col] = r * n
                jac[rows, col + 1] = (g / r) * ex
                jac[rows, col + 2] = (g / r) * ey
        check("tube Jacobian", s.cancel(jac.det()**2 - g**12 / r**2) == 0)
        b = s.zeros(18, 6)
        for k, (i, j) in enumerate(combinations(range(4), 2)):
            linear = n.cross(t[i] * w[j] - t[j] * w[i])
            error = h[i].cross(h[j]) / g - linear - (g / r**2) * w[i].cross(w[j])
            check("scaled curvature", error.applyfunc(s.expand) == s.zeros(3, 1))
            for col, l in enumerate(others):
                for a, unit in enumerate((ex, ey)):
                    b[3*k:3*k+3, 2*col+a] = (
                        t[i] * int(j == l) - t[j] * int(i == l)) * n.cross(unit)
        P = b * (b.T * b).inv() * b.T
        check("constant covariance", P**2 == P and P.T == P and P.trace() == 6)


def lattice_ranks():
    # Exact 4^4 torus. A flat noncentral connection is a constant color
    # rotation with charged phases (3+4i)/5, (3-4i)/5 along axis one.
    phases = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for central in (True, False):
        rank = 0
        for charge in (-1, 0, 1):
            z = (5, 0) if central or charge == 0 else (3, 4 * charge)
            for p in product(phases, repeat=4):
                d = [(5*(a-1), 5*b) for a, b in p]
                a, b = p[0]
                d[0] = (a*z[0]-b*z[1]-5, a*z[1]+b*z[0])
                # If any d_i is nonzero the three rows (i,j), j != i
                # have a nonzero 3x3 minor in the columns j != i.
                nonzero = [j for j in range(4) if d[j] != (0, 0)]
                if nonzero:
                    w = d[nonzero[0]]
                    check("curl minor", (w[0]**2 + w[1]**2)**3 > 0)
                    rank += 3
                else:
                    check("flat harmonic", all(u == (0, 0) for u in d))
        check("Hessian ranks", rank == 9*4**4 - (9 if central else 3))


def contacts():
    X = s.Matrix([[0, 1], [1, 0]])
    Y = s.Matrix([[0, -s.I], [s.I, 0]])
    Z = s.diag(1, -1)
    gamma = [s.kronecker_product(Y, M) for M in (X, Y, Z)]
    gamma.append(s.kronecker_product(X, s.eye(2)))
    C = s.diag(-s.I*Y, s.I*Y)
    planes = list(combinations(range(4), 2))
    for i, j in planes:
        B = gamma[i] * gamma[j]
        check("shift contact", -2*C*B*C.inv() == 2*B.T)
        for k in range(4):
            check("one leg calibration", -B.T*C*gamma[k] == C*B*gamma[k])
            check("symbol extraction", gamma[k]**2 == s.eye(4))
    # pi^2 |x|^4 times the scalar Hessian on the fourth axis.
    H = s.diag(-1, -1, -1, 3) / 2
    K = s.zeros(6)
    for a, (i, j) in enumerate(planes):
        for b, (r, u) in enumerate(planes):
            K[a, b] = (-H[i, r]*int(j == u) + H[i, u]*int(j == r)
                       + H[j, r]*int(i == u) - H[j, u]*int(i == r))
            check("curvature pairing", K[a, b] == int(a == b)*(1-2*int(j == 3)))
    check("plane response", K**2 == s.eye(6))
    k = s.Matrix(s.symbols("k1:5"))
    for i, j in planes:
        curl = k[i]*s.eye(4)[:, j] - k[j]*s.eye(4)[:, i]
        check("gauge contact", (k*k.T*curl).applyfunc(s.expand) == s.zeros(4, 1))


if __name__ == "__main__":
    group_identities()
    constant_chart()
    lattice_ranks()
    contacts()
    print(dict(sorted(counts.items())))
    print(sum(counts.values()), "exact checks")

