"""Finite sign, contact and independent photon tests in the transfer basis.

Use python3 -I -B check_wilson_action.py with SymPy installed.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

import sympy as s


X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -s.I], [s.I, 0]])
Z = s.diag(1, -1)
pauli = [X, Y, Z]
unit = s.eye(4)
axes = range(4)
time = s.kronecker_product(Z, s.eye(2))
gamma = [time]+[s.kronecker_product(-Y, p) for p in pauli]
C = s.kronecker_product(X, s.I*Y)
R = -C*time
planes = list(combinations(axes, 2))
blade = {(i, j): (gamma[i]*gamma[j]-gamma[j]*gamma[i])/2
         for i, j in product(axes, repeat=2)}
counts = Counter()


def check(label, left, right):
    diff = (left-right).applyfunc(s.expand)
    if diff != s.zeros(*diff.shape):
        raise AssertionError((label, diff))
    counts[label] += 1


def slash(p):
    return sum((x*g for x, g in zip(p, gamma)), s.zeros(4))


def spin():
    check("C", C.T, -C)
    check("C", C*C, -unit)
    check("R", R, R.H)
    check("R", R, R.T)
    check("R", R*R, unit)
    check("R", time*C, R)
    check("R", R*C, -C*R)
    for i, g in enumerate(gamma):
        check("C", g.T*C, -C*g)
        check("R", R*g.conjugate()*R, (-1 if i == 0 else 1)*g)
        for j, h in enumerate(gamma):
            check("Clifford", g*h+h*g, 2*int(i == j)*unit)
        if i:
            check("electric jump", time*g*time, -g)
    chirality = time*gamma[1]*gamma[2]*gamma[3]
    for sign in (-1, 1):
        E = s.eye(2).col_join(-sign*s.eye(2))/s.sqrt(2)
        check("Weyl", E.H*E, s.eye(2))
        check("Weyl", chirality*E, sign*E)
        check("Weyl", chirality*R*E, -sign*R*E)
        check("Weyl", E.T*C*time*R*E, -s.eye(2))
        for g in gamma:
            check("Weyl", E.T*C*g*E, s.zeros(2))
        for j in range(3):
            check("Weyl", -s.I*E.T*C*gamma[1+j]*R*E, sign*pauli[j].T)
    for i, j in planes:
        b = blade[i, j]
        check("gluino jump", (C*b*time*R).T, b)
        check("adjoint", (-1 if i == 0 else 1)*(C*b*time).conjugate()*R,
              R.T*C*b*time)
        for mu, g in enumerate(gamma):
            check("potential", C*b*g+(C*b*g).T,
                  2*C*(gamma[i]*int(j == mu)-gamma[j]*int(i == mu)))


def contacts():
    def twoform(ij):
        i, j = ij
        return unit[:, i]*unit[:, j].T-unit[:, j]*unit[:, i].T

    for ij, kl in combinations_with_replacement(planes, 2):
        f, h = twoform(ij), twoform(kl)
        stress = f*h.T+h*f.T-s.trace(f*h.T)*unit/2
        for mu, g in enumerate(gamma):
            check("Maxwell", blade[ij]*g*blade[kl]+blade[kl]*g*blade[ij],
                  2*slash(stress[mu, :]))
    for x, y in product(unit.columnspace(), repeat=2):
        v = s.Matrix([(x.T*C*g*y)[0] for g in gamma])
        dyad = (x*y.T+y*x.T)*C
        check("Fierz", sum((g*dyad*g for g in gamma), s.zeros(4)), -slash(v))
        for rho, g in enumerate(gamma):
            left = sum((gamma[j]*dyad*blade[rho, j] for j in axes), s.zeros(4))
            check("spin stress", left, g*(dyad-slash(v))+2*v[rho]*unit)
            right = -sum((blade[rho, j]*dyad*gamma[j] for j in axes), s.zeros(4))
            check("spin Jacobi", right, (dyad-slash(v))*g+2*v[rho]*unit)


def photon():
    # Independent mixed square from the reflected gluino norm on one
    # transverse photon. No use of the stress or Fierz contractions.
    for v in ((1, 0, 0), (0, 0, -1), (3, -4, 0), (2, 1, 2),
              (-1, 2, -2), (4, 7, -4), (2, -3, 1)):
        p = s.Matrix(v)
        r = s.sqrt(p.dot(p))
        g = slash([0, *p])
        W = R*(time+s.I*g/r)*C/2
        check("reflection", W.H, W)
        check("reflection", W*W, W)
        check("reflection", W.T, (unit-s.I*time*g/r)/2)
        transverse = s.eye(3)-p*p.T/r**2
        for e in [*s.eye(3).columnspace(), s.Matrix([1, s.I, 2-s.I])]:
            a = transverse*e
            M = C*(s.I*g+r*time)*slash([0, *a])*time/s.sqrt(2*r)
            L = M.conjugate()*W*M.T
            check("photon", L+R*L.T*R,
                  -2*(a.H*a)[0]*(C*(r*time+s.I*g)*R).T)


if __name__ == "__main__":
    spin()
    contacts()
    photon()
    for label, count in sorted(counts.items()):
        print(label, count)
    print("passed", sum(counts.values()))

