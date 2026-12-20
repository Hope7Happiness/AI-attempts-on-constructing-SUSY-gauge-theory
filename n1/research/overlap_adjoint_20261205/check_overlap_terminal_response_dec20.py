"""Exact terminal response algebra and tree counts, issue #305.

Li Botao, operator. OpenAI Codex GPT-6 /root. Uses SymPy.
"""
from collections import Counter
from itertools import product
import sympy as s

checks = Counter()


def test(name, val):
    if not val:
        raise AssertionError(name)
    checks[name] += 1


def rotation(i, j, n):
    a, b = 1-n*n, 2*n
    R = s.eye(4)
    R[i, i] = R[j, j] = s.Rational(a, 1+n*n)
    R[i, j] = -s.Rational(b, 1+n*n)
    R[j, i] = -R[i, j]
    return R


def derivatives():
    # Test Schur algebra (independent of charge) on noncommuting blocks.
    # A dual-number lift computes the derivative of the direct inverse.
    def lift(U, dU):
        return U.row_join(dU).col_join(s.zeros(*U.shape).row_join(U))

    I = s.eye(4)
    E = s.eye(2)
    J = s.zeros(4)
    J[1, 2], J[2, 1] = 1, -1
    for b, m, k, n in product((3, 9, 81), (0, 2), (1, 2, 4), (2, 3)):
        c = s.Rational(b-1, 2*b)
        t = 1/(b*c)
        U = s.diag(-s.eye(2), s.eye(2))*rotation(0, 1, m)*rotation(2, 3, n)
        D = (I+U)/2
        K = J.copy()
        K[0, 1], K[1, 0] = 1, -1
        dD = K*U/2
        Q = (rotation(0, 2, k)*rotation(1, 3, 3))[:2, :]
        dQ = Q*J
        P, dP = Q.T*Q, dQ.T*Q+Q.T*dQ
        test("circle", D.T*D == D*D.T == (D+D.T)/2)
        test("fine kernel", (D.rank() == 2) == (not m))
        test("frame", Q*Q.T == E and dQ*Q.T+Q*dQ.T == s.zeros(2))
        test("noncommuting", D*P != P*D and dP != s.zeros(4))
        A = D+t*P
        test("zero top", (A.det() == 0) == (m == 0 and k == 1))
        if m == 0 and k == 1:
            # This frame misses a zero mode. The top law assigns it zero weight.
            test("common kernel", D.col_join(Q).rank() < 4)
            continue
        M = A.inv()
        test("left", (M+M.T)/2 == M.T*(D.T*D+t*P)*M)
        test("right", (M+M.T)/2 == M*(D*D.T+t*P)*M.T)
        Y = t*Q*M*Q.T
        test("contraction", (E-Y.T*Y).is_positive_semidefinite)
        dS = (t*Q*M*dD*M*Q.T-t*(E-Y)*dQ*M*Q.T-t*Q*M*dQ.T*(E-Y))/c
        Q1, Q2 = lift(Q, dQ), lift(Q.T, dQ.T)
        dual = (I-t*Q1*(lift(D, dD)+t*Q2*Q1).inv()*Q2)/c
        test("value", dual[:2, :2] == (E-Y)/c)
        test("derivative", dual[:2, 2:] == dS)
        test("nontrivial", dS != s.zeros(2))
        if m == 0:
            # The off-block generator alone is tangent to the kernel stratum.
            tangent = (I-t*Q1*(lift(D, J*U/2)+t*Q2*Q1).inv()*Q2)/c
            test("tangent", tangent[:2, 2:] == s.zeros(2))
        test("log determinant", (M*(dD+t*dP)).trace()*A.det()
             == sum(A.cofactor(i,j)*(dD+t*dP)[i,j]
                    for i, j in product(range(4), repeat=2)))


def paths():
    for b in (3, 9):
        n = Counter()
        tree = {}
        for x in product(range(b), repeat=4):
            current = [0]*4
            path = []
            r = b//3
            while r:
                for i in range(4):
                    for j in range(x[i]//r % 3):
                        for a in range(r):
                            e = tuple(current), i
                            n[e] += 1
                            current[i] += 1
                            child = tuple(current)
                            test("parent", tree.setdefault(child, e) == e)
                            path.append(e)
                r //= 3
            test("endpoint", tuple(current) == x)
            test("path", len(path) == len(set(path)) == sum(x) <= 4*b)
        test("tree", len(n) == len(tree) == b**4-1)
        test("descendants", sum(n.values()) == 2*(b-1)*b**4)
        test("squared support", sum(n.values()) <= 4*b*b**4)


if __name__ == "__main__":
    derivatives()
    paths()
    print("PASS terminal derivative", sum(checks.values()), dict(checks))
