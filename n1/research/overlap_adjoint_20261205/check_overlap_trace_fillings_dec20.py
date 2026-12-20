"""Exact tests of the terminal trace comparison. Issue #305.

Li Botao, operator. OpenAI Codex GPT-6 /root.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import sympy as s

checks = Counter()


def test(name, val):
    if not val:
        raise AssertionError(name)
    checks[name] += 1


def rotations():
    # Complex orthogonal continuations of real adjoint motions. Transpose
    # and Hermitian adjoint give different products on these rays.
    def rot(w):
        c, d = (1-w*w)/(1+w*w), 2*w/(1+w*w)
        return s.Matrix([[c, -d, 0], [d, c, 0], [0, 0, 1]]).applyfunc(s.expand_complex)
    I = s.eye(3)
    for z in (s.I/60, (1+s.I)/90, -s.I/120):
        r = rot(z)
        test("orthogonal continuation", (r*r.T).expand() == I and (r*r.H).expand() != I)
        for n in (1, 2, 3):
            Q0 = I.row_join(I).row_join(I).row_join(I)/2
            X = r.row_join(r if n > 1 else I).row_join(r if n > 2 else I).row_join(I)/2
            Y = (X.T*X-Q0.T*Q0).expand()
            test("coisometry", (X*X.T).expand() == I and (X*X.H).expand() != I)
            test("support", (X-Q0)[:, 3*n:] == s.zeros(3, 12-3*n))
            test("rank", 0 < Y.rank() <= 2*I.rows)
            test("transpose", Y == Y.T and Y != Y.H)
            test("product rule", Y == ((X-Q0).T*X+Q0.T*(X-Q0)).expand())


def costs():
    for N in (32, 96, 288, 864):
        V, b = N**4, N//32
        for h in (N, N**2, N**4, N**6):
            # h denotes the squared Hilbert-Schmidt inverse norm.
            W = 1+Q(h, V)
            descendants = 4*b*V
            test("tree cost", Q(descendants*h, N*N*V*V) <= W)
            for j, g in product((1, 3, 5, N), (1, N, V)):
                # Each local model multiplier contributes at most j h
                # after summing. g is an incident maximum inverse margin.
                scale = 4+Q(j*h, V)+Q(descendants*h, N*N*V*V)
                test("summability", scale <= (5+j)*W)
                d = Q(1, 1+N+g)
                a = d*d/(1024*(1+N))
                test("incident scale", 8*a <= d/2 and a*(N+d**-2) <= 1)
    for B, T, x in product((1, 5, 100, 10000), (1, 2, 7), (1, 5, 9198)):
        H = 1+Q(T*x*x, B)
        test("trace comparison", T*x*x/H <= B)
    p = Q(28)
    test("log power", Q(7, 3)*(1-2/p) == Q(13, 6))
    test("beta power", 1-Q(7, 6)*(1-2/p) == -Q(1, 12))
    for j in range(1, 121):
        rho = Q(1, 3)+Q(1, 2*j)
        p = 2*j
        test("first power", Q(3, 2)-rho < Q(7, 6)*(1-Q(1, 2*p)))
        test("admissible row", Q(1, 3) < rho <= 1)


if __name__ == "__main__":
    rotations()
    costs()
    print("PASS trace fillings", sum(checks.values()), dict(checks))
