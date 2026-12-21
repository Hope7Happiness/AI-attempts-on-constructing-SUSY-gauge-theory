"""Checks of tree variation, two half-kernels, curl incidence and gap powers."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt
import sympy as sp

counts = Counter()


def check(label, statement):
    if not statement:
        raise AssertionError(label)
    counts[label] += 1


def steps(y, b):
    v = [0]*3
    d = b//3
    while d:
        for mu in range(3):
            for _ in range(d*((y[mu]//d) % 3)):
                yield tuple(v), mu
                v[mu] += 1
        d //= 3
    check("endpoint", tuple(v) == y)


def trees():
    for b in (1, 3, 9, 27):
        path = {y: tuple(steps(y, b)) for y in product(range(b), repeat=3)}
        sizes = Counter(e for s in path.values() for e in s)
        check("edge count", len(sizes) == b**3-1)
        check("variation count", sum(sizes.values()) == 3*b**3*(b-1)//2)
        check("sqrt bound", sum(isqrt(q)+1 for q in sizes.values()) <= 15*b**3)
        for y, s in path.items():
            for j, (v, axis) in enumerate(s):
                check("common prefix", path[v] == s[:j] and axis < 3)
            H = 1
            while H <= b:
                corner = tuple((i//H)*H for i in y)
                first = path[corner]
                check("subcube prefix", first == s[:len(first)])
                rest = tuple((tuple(i-j for i, j in zip(u, corner)), axis)
                             for u, axis in s[len(first):])
                check("subcube suffix", rest == path[tuple(i % H for i in y)])
                H *= 3
    for b in (3, 9, 27, 81, 243, 729):
        d = b//3
        while d:
            check("level coefficient", (b//(3*d))**3*27*6*d*d == 6*b**3//d)
            d //= 3
    for v in range(1, 120):
        check("Fourier shell", (2*v+1)**4-(2*v-1)**4 <= 80*v**3)


def two_ends():
    # Independent spatial bonds in the two temporal transitions.
    # q_0(U,V) = tr(V U^{-1})/2 with left and right generator choices.
    I = sp.eye(2)
    sigma = (sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]),
             sp.diag(1, -1))
    X = [-sp.I*S/2 for S in sigma]
    links = [(3*I+8*T)/5 for T in X]
    for U, V, W in product(links, repeat=3):
        for right, x in product((False, True), X):
            dV = V*x if right else x*V
            dVi = -V.H*dV*V.H
            a = sp.trace(dV*U.H).expand()/2
            b = sp.trace(W*dVi).expand()/2
            earlier = U.H*V if right else V*U.H
            later = V.H*W if right else W*V.H
            q1 = -sp.trace(x*earlier).expand()
            q2 = -sp.trace(x*later).expand()
            check("final derivative", a == -q1/2)
            check("initial derivative", b == q2/2)
            check("reflected sign", a*b/4 == -q1*q2/16)
            check("single kernel Hessian", sp.trace(x*x*V*U.H).expand()/2 ==
                  -sp.trace(V*U.H).expand()/8)
    # A finite, nonconstant central multiplication and skew derivatives.
    # This checks which two factors receive the derivatives.
    for n in (3, 5, 7):
        R = sp.Matrix(n, n, lambda i, j: int((i-j-1) % n == 0))
        D = R-R.T
        L = 4*sp.eye(n)+R+R.T
        W = sp.diag(*range(1, n+1))
        B = W*W
        K, T = L*L, L*B*L
        check("commuting kinetic", D*L == L*D and D.T == -D)
        check("central hit detector", D*B != B*D)
        for N in (3, 5, 7):
            Z = sp.trace(T**N)
            Y = W*L*T**((N-1)//2)
            A = W*D*L*T**((N-1)//2)
            check("unit column", sp.trace(Y.T*Y) == Z)
            for power in range(3):
                M = W**power
                # K(U,V) differentiated in V amounts to K D^T.
                direct = sp.trace(K*D.T*B*M*D*K*B*(K*B)**(N-2))
                check("two kernels", sp.trace(A.T*M*A) == direct)
                wrong = sp.trace((D*W*L).T*M*(D*W*L)*T**(N-1))
                check("placement sensitive", wrong != direct)


def curl():
    # Fourier symbols of the forward four-dimensional exterior derivative.
    # Symmetric real doubling is unnecessary for the projection test.
    pairs = list(combinations(range(4), 2))
    for p in product((1, -1, sp.I, -sp.I), repeat=4):
        d = [j-1 for j in p]
        C = sp.zeros(6, 4)
        for r, (i, j) in enumerate(pairs):
            C[r, i], C[r, j] = -d[j], d[i]
        scale = sum(x*sp.conjugate(x) for x in d)
        P = (C*C.H/scale).expand() if scale else sp.zeros(6)
        check("projection", (P*P-P).expand().is_zero_matrix and P.H == P)
        check("rank", sp.trace(P) == (3 if scale else 0))
    for N in (3, 6, 9):
        for mu, nu in pairs:
            for left, down in product((0, 1), repeat=2):
                anchors = defaultdict(int)
                for y in product(range(N), repeat=3):
                    at = [0, *y]
                    at[mu] -= left
                    at[nu] -= down
                    anchors[tuple(i % N for i in at)] += 1
                check("leaf incidence", max(anchors.values()) == 1)


def time():
    for p in range(3, 60, 2):
        for f in range(1, (p-1)//2+1):
            check("time groups", 2*(p-f) >= p+1)
        check("Ward transports", p+1-1+3-6 == p-3)
        check("variation", p+1-1-3 == p-3)
        check("current", p+1-1+2-3-2 == p-3)
        check("derivative on path", 3+3-6 == 0)
    for N in range(36, 340):
        for r in range(1, (N-4)//2+1):
            s = N-4-r
            v = min(r, N//3)
            check("gap placement", v <= 2*r and N-6-v <= 2*s and 0 < v < N-6)
            check("Holder", Q(1, 2)+Q(1, N)+Q(2*(N-4)-(N-6), 2*N) == 1)
    for n in range(1, 50):
        check("contact economy", 3*n+5*n == 8*n)
        check("leaf power", Q(n, 2)*Q(1, 2) == Q(n, 4))
        check("bad time count", 2*isqrt(n)+7 <= 9*isqrt(n))


if __name__ == "__main__":
    trees()
    two_ends()
    curl()
    time()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")
