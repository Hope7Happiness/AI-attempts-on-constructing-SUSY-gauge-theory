"""Finite exact identities used in the estimates on hierarchical terminal rows."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

import sympy as s


counts = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def path(R, point):
    x = [0]*4
    word = Counter()
    while R > 1:
        R //= 3
        for i in range(4):
            steps = (point[i]//R % 3)*R
            for _ in range(steps):
                word[tuple(x), i] += 1
                x[i] += 1
    check("endpoint", tuple(x) == point and len(word) == sum(point))
    return word


def carry(x, i, R):
    y = list(x)
    y[i] += 1
    a = path(R, x)
    a[x, i] += 1
    a.subtract(path(R, tuple(y)))
    return a


def geometry():
    # Test d-divisibility and separated coordinates at finite smaller levels.
    # The eventual asymptotic condition d^12 <= R is used only in the proof.
    for d in (3, 9, 27):
        for R in (3*d, 9*d, 27*d):
            h = R//3
            low = [x for x in range(h) if d//3 <= x % d < 2*d//3]
            check("count", len(low)**3 == (R//9)**3)
            subset = sorted(set(low[:2]+low[-2:]+[low[len(low)//2]]))
            used = set()
            for a, b, c in product(subset, repeat=3):
                ends = [(h-1, a, h+b, c), (a, h-1, h+b, c)]
                currents = [carry(x, i, R) for i, x in enumerate(ends)]
                for i in (0, 1):
                    ray = [(tuple(t*int(i == j) for j in range(4)), i)
                           for t in range(h)]
                    check("unique_ray", all(currents[i][e] == -1 and
                                             currents[1-i][e] == 0 for e in ray))
                    for step in (0, 1):
                        y = list(ends[i])
                        y[i] += step
                        check("disjoint", tuple(y) not in used)
                        used.add(tuple(y))
                        check("other_step", y[i]//d == (y[i]+2*step-1)//d)
                        for j in range(4):
                            if j != i:
                                check("interior", (y[j]-d//3)//d == (y[j]+d//3)//d)
                v = [sum(x*x for x in row.values())-h for row in currents]
                off = sum(x*currents[1][k] for k, x in currents[0].items())
                check("gram", min(v) >= 0 and v[0]*v[1] >= off*off)
    # Smaller-scale wrapping boundaries do not masquerade as larger-scale marks.
    for R in (3, 9, 27, 81):
        x = R//3
        for S in (3, 9, 27, 81):
            if S != R:
                check("distinct_valuation", x % S != S//3)


def spin_and_polar():
    pauli = [s.Matrix([[0, 1], [1, 0]]), s.Matrix([[0, -s.I], [s.I, 0]]),
             s.diag(1, -1)]
    kron = s.kronecker_product
    gammas = [kron(pauli[0], p) for p in pauli]+[kron(pauli[2], s.eye(2))]
    rot = [s.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]]),
           s.Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]]),
           s.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]]),
           s.diag(-1, -1, 1)]
    unit = s.eye(12)
    m = s.symbols('m', real=True)
    for twist in product((-1, 1), repeat=4):
        increments = []
        for sign, g, U in zip(twist, gammas, rot):
            T = kron(s.eye(4), sign*U)
            left = kron((s.eye(4)-g)/2, s.eye(3))
            right = unit-left
            P = left*(unit-T)
            Qr = right*(unit-T.H)
            inc = P+Qr
            increments.append(inc)
            check("one_direction", inc*inc.H == inc+inc.H)
            check("forward_projection", P.H*P == P+P.H)
            check("backward_projection", Qr.H*Qr == Qr+Qr.H)
            check("joined_grad", P.H*P+Qr.H*Qr == (unit-T.H)*(unit-T))
        H = sum(increments, -unit)
        mixed = sum((x*y.H for i, x in enumerate(increments)
                     for j, y in enumerate(increments) if i != j), s.zeros(12))
        check("polar_square", H*H.H-unit == mixed)
        check("noncommuting", increments[0]*increments[1] != increments[1]*increments[0])
    # Use independent rotations at the two endpoints on one terminal spinor.
    for g in gammas:
        P = kron((s.eye(4)-g)/2, s.eye(3))
        for X, Y in product(rot, repeat=2):
            a, b = [kron(s.eye(4), U) for U in (X, Y)]
            left = m*a+P*(a-b)
            right = m*b+(unit-P)*(b-a)
            target = 2*m**2*unit+(1+m)*(a-b).H*(a-b)
            check("mass_identity", (left.H*left+right.H*right-target).expand()
                  == s.zeros(12))


def adjoint():
    eye = s.eye(3)
    for v in product(range(-2, 3), repeat=3):
        p = s.Matrix(v)
        t = p.dot(p)
        q = 2*p/(1+t)
        w = s.Rational(1-t, 1+t)
        x, y, z = q
        cross = s.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])
        A = eye+2*w*cross+2*cross*cross
        check("rotation", A.T*A == eye and A.det() == 1)
        check("quaternion", (eye-A).T*(eye-A) == 4*(q.dot(q)*eye-q*q.T))


def powers():
    check("radius", Q(25*2-1, 2)/Q(99, 4) == Q(98, 99))
    check("sparse", 5*Q(1, 48)-1 < -(1+Q(1, 12))/5)
    check("dense", 5*Q(1, 36)-1 < -(1+Q(1, 12))/4)
    check("layer", 4*Q(1, 6) < 1 and 12 > 8+1)
    for d in (3**n for n in range(4, 11)):
        check("range", 2*(d//25) <= d//10)


if __name__ == "__main__":
    geometry()
    spin_and_polar()
    adjoint()
    powers()
    print("hierarchical spectrum", dict(counts), "total", sum(counts.values()))
