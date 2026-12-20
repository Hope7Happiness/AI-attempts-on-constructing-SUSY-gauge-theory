"""Exact algebra and powers in time_adjoint.md, with both spin bases."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

import sympy as s

counts = Counter()


def test(section, ok):
    if not ok:
        raise AssertionError(section)
    counts[section] += 1


# The Euclidean matrices and continuation in README.md Sections 1 and 7.
x = s.Matrix([[0, 1], [1, 0]])
y = s.Matrix([[0, -s.I], [s.I, 0]])
z = s.diag(1, -1)
kron = s.kronecker_product
p = s.symbols("p1:4", real=True)
mass, energy = s.symbols("M E", positive=True)
r2 = sum(u*u for u in p)
for time, sign, charge, reflect in (
        (z, -1, kron(x, s.I*y), -1),
        (x, 1, kron(-z, s.I*y), 1)):
    gamma0 = kron(time, s.eye(2))
    partner = reflect*charge*gamma0
    test("partner involution", partner*partner.conjugate() == s.eye(4))
    test("unitary charge", charge.H*charge == s.eye(4))
    space = [-s.I*kron(sign*y, sigma) for sigma in (x, y, z)]
    curl = sum((u*(gamma0*g-g*gamma0)/2 for u, g in zip(p, space)), s.zeros(4))
    test("curl square", (curl.H*curl).expand() == r2*s.eye(4))
    for sp, sm in product((-1, 1), repeat=2):
        matrix = sp*curl + sm*mass*gamma0
        test("dispersion", (matrix*matrix).expand() == (r2+mass**2)*s.eye(4))
        spin = (energy*s.eye(4) + matrix)/(2*energy)
        test("projector", (4*energy**2*(spin*spin-spin)).expand() ==
             (r2+mass**2-energy**2)*s.eye(4))
        test("rank", spin.trace().expand() == 2)
        mult = charge*curl
        test("temporal spin trace", (mult*spin*mult.H).trace().expand() == 2*r2)

for b, d in product(range(1, 72), [F(1, 8), F(1, 3), F(1, 2), F(1)]):
    for scale in (F(1), F(3, 2), F(2)):
        q = d*scale/12
        test("lower exponent", q*(2*b**2-q) >= b**2*d/12)
        test("upper exponent", q*(2*b**2-q) <= b**2*d/3)
        test("opposite sign", q*(2*b**2-q) == b**4-(b**2-q)**2 > 0)
        test("forward sign", b**4-(b**2+q)**2 < 0)
    for divisor in (560, 280):
        shell = ((2*d/b)**7-(d/b)**7)/divisor
        test("free shell", b**6 * shell / b**12 ==
             (2**7-1)*d**7 / (divisor*b**13))
    test("UV integral", F(b**6, b**18*b) == F(1, b**13))
    for k in range(21):
        radius = F(k, 40*b)
        test("Plancherel loss", 2*b*radius <= 1)
        test("Jacobian square", (radius**2+d**2)/d**2 >= 1)
        test("shell units", b**6*F(1, b**3)*F(1, b**2)*F(1, b) == 1)

print(dict(counts))
print("PASS", sum(counts.values()))
