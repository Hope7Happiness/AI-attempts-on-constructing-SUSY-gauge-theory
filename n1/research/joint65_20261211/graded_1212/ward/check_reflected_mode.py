"""Independent mode-norm check for the ultraviolet charge algebra.

Uses creation-wave reflection at each nonzero momentum instead of
a Jacobi or Fierz contraction. Requires SymPy.
"""

import sympy as s


X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -s.I], [s.I, 0]])
Z = s.diag(1, -1)
gammas = [s.kronecker_product(Y, j) for j in (X, Y, Z)]
time = s.kronecker_product(X, s.eye(2))
C = s.diag(-s.I*Y, s.I*Y)
R = C*time


def slash(p):
    return sum((p[i]*gammas[i] for i in range(3)), s.zeros(4))


def equal(a, b):
    if (a-b).applyfunc(s.expand) != s.zeros(4):
        raise AssertionError(a-b)


def test():
    count = 0
    for vector in ((0, 0, 1), (0, 0, -1), (3, 0, 4), (2, 1, -2),
                   (1, -2, 2), (4, 4, 7), (0, -1, 0), (-4, 4, 7)):
        p = s.Matrix(vector)
        r = s.sqrt(p.dot(p))
        spin = slash(p)
        W = R*(-time-s.I*spin/r)*C
        equal(W, W.H)
        equal(W*W, 2*W)
        if W.trace() != 4:
            raise AssertionError(W)
        count += 3
        transverse = s.eye(3)-p*p.T/r**2
        pol = list(s.eye(3).columnspace())
        pol += [s.Matrix([1, 2, 3]), s.Matrix([1, s.I, 1-s.I])]
        for e in pol:
            a = transverse*e
            M = C*(s.I*spin+r*time)*slash(a)*time/s.sqrt(2*r)
            L = M.conjugate()*W*M.T
            equal(L+R*L.T*R, 4*(a.H*a)[0]*(C*(r*time+s.I*spin)*R).T)
            count += 1
    print(count, "independent reflected mode checks")


if __name__ == "__main__":
    test()
