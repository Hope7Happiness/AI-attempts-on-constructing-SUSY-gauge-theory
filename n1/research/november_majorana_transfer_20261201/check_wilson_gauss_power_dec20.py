"""Finite algebra and exponent checks for the two Wilson adjoint bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from sympy import I, Matrix, Rational, diag, eye, symbols, trace

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def plaquette():
    generators = [-I*a/2 for a in (Matrix([[0, 1], [1, 0]]),
                                    Matrix([[0, -I], [I, 0]]),
                                    diag(1, -1))]
    orientation = (1, 1, -1, -1)
    for a, b, i, j in product(range(4), range(4), range(3), range(3)):
        x = orientation[a]*generators[i]
        y = orientation[b]*generators[j]
        # Second derivative of 1-tr(U_f)/2, symmetrized also
        # for two derivatives on the same bond.
        d = -trace(x*y+y*x)/4
        check("curl factor", 4*d == orientation[a]*orientation[b]*(i == j))
        check("traceless order", trace(x*y-y*x) == 0)
    for vec in product((1, -1, I, -I), repeat=3):
        d = Matrix([x-1 for x in vec])
        s = (d.H*d)[0].expand()
        h = (s*eye(3)-d*d.H).expand()
        check("longitudinal", (h*d).expand().is_zero_matrix)
        check("transverse", (h*h-s*h).expand().is_zero_matrix)
        for n in (1, 3, 4):
            r = (eye(3)-h*h/24**2).expand()
            check("positive polynomial", (h*r**n -
                  (1-s*s/24**2)**n*h).expand().is_zero_matrix)
            check("diagonal", h[0, 0] >= 0 and 0 <= s <= 12)


def lift():
    j = eye(9)
    for a in range(9):
        j[a, a] = a+1
        j[a, (a+1) % 9] = Rational((-1)**a, 3)
    inv = j.inv()
    check("invertible", j*inv == eye(9))
    for row in range(3):
        for coord in range(3):
            v = inv[:, 3*row+coord]
            for k in range(9):
                check("others frozen", (j[k, :]*v)[0] == int(k == 3*row+coord))
    for r in range(9):
        change = eye(9)
        change[r, (r+5) % 9] = 13
        deriv = -inv*change*inv
        check("inverse derivative", (change*inv+j*deriv).is_zero_matrix)
    for a, b in product(range(-3, 4), repeat=2):
        m = Matrix([[1, a, 0], [0, 1, b], [0, 0, 1]])
        for j in range(3):
            normal = m[(j+1) % 3, :].cross(m[(j+2) % 3, :])
            sq = normal.dot(normal)
            r = m[j, :].dot(normal)
            v = m.inv()[:, j]
            check("row distance", r**2*v.dot(v) == sq)
            check("reciprocal", normal.T == r*v)
    z, y = symbols("z y")
    f = Matrix([[1, z, 0], [0, 1, y], [0, 0, 1]])
    check("derivative order", f.diff(z)*f.diff(y) != f.diff(y)*f.diff(z))


def powers():
    check("box", F(5*5, 4) < 7)
    check("Hessian error", 5-20 < -7)
    check("other terms", 5-32 < -7)
    check("inverse cutoff", -16+2*7 < 0)
    check("cutoff derivative", -16+8+516 == 508)
    check("lift divergence", 508+8 <= 520)
    check("weighted derivative", -700+8+600 < 0)
    check("row contradiction", 2*700 < 2*1994)
    check("excess sum", (3+10)*90+2 == 1172 < 1200)
    check("deficit sum", 3*90+1 == 271 < 1200)
    check("move radius", 4416000 == 92*48000)
    check("deficit gap", 90-92 < -1)
    check("operator movement", 48000 == 2*24000)
    for l in range(2, 155):
        n = l**5
        check("Fourier weight", F(9, 16*24**2) < 1 and
              1-n*F(9, 16*24**2*n) >= F(1, 2))
        check("floor bound", F(1, l) <= F(2, l+1))
        check("scaled tests", F(1, 6*l**1400) > F(1, l**3988))
        check("cube support", 3*(l**90+1)**3 <= l**300)
        if l >= 121:
            check("three bonds", 4*(30*n+61)+3 <= l**6)


if __name__ == "__main__":
    plaquette()
    lift()
    powers()
    print(dict(counts))
    print("PASS", sum(counts.values()))
