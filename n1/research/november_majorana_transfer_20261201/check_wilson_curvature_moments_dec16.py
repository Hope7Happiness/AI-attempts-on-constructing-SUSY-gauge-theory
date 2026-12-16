"""Finite checks for local signed-curvature moments."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def repetitions():
    for s in (1, 2, 4, 8):
        D = 32*s
        for x in range(D):
            for size in (s, 3*s, 8*s):
                viable = [(x-o) % D for o in (0, D//2)
                          if 1 <= (x-o) % D <= D-size]
                test('offset', len(viable) >= 1)
                for a in viable:
                    b = a+size-1
                    test('mirror', 0 < D-b <= D-a < D)
                    for i in range(4):
                        u, v = (a, b) if i % 2 == 0 else (D-b, D-a)
                        test('interior', i*D < i*D+u <= i*D+v < (i+1)*D)
        for k, n in product((1, 2, 8, 32), (2, 4, 6)):
            H = k*D
            N = n*H
            V = N**4
            test('count', (N//D)**4 == (N//H)**4*k**4)
            test('even', (N//D) % 2 == 0)
            for ell in (1, 9, 16):
                cost = F(D**4, V)*(N//H)**4*(H**3*ell+k**4)
                test('amortization', cost == 1+F(D**4*ell, H))


def projection():
    import sympy as sp
    # One real color on an open cube. Delete the edges of the chosen tree.
    for n in (2, 3, 4):
        sites = list(product((0, 1), repeat=n))

        def forward(x, i):
            return x[:i]+(1,)+x[i+1:]

        edges = [(x, i) for x in sites for i in range(n) if not x[i]]
        faces = [(x, i, j) for x in sites for i, j in combinations(range(n), 2)
                 if not x[i] and not x[j]]
        A = sp.zeros(len(faces), len(edges))
        for k, (x, i, j) in enumerate(faces):
            for y, l, c in ((x, i, 1), (forward(x, i), j, 1),
                            (forward(x, j), i, -1), (x, j, -1)):
                A[k, edges.index((y, l))] = c
        P = None
        for root in sites:
            # Last non-root coordinate is the last edge into a vertex.
            keep = [k for k, (x, i) in enumerate(edges)
                    if x[i+1:] != root[i+1:]]
            B = A[:, keep]
            test('tree', B.cols == len(edges)-len(sites)+1)
            G = B.T*B
            test('precision', G.det() > 0)
            C = B*G.inv()*B.T
            test('orthogonal', C == C.T and C*C == C and C*A == A)
            if P is None:
                P = C
            test('tree independence', P == C)
            for k in range(C.rows):
                test('contraction', 0 <= C[k, k] <= 1)
            if n == 4:
                L = sp.diag(*([sp.Matrix([[1, -1, 1, -1]])]*6))
                test('simultaneous', L*L.T == 4*sp.eye(6))
                test('joint complement', L*(sp.eye(24)-C)*L.T ==
                     (L-L*C)*(L-L*C).T)


def paths():
    import sympy as sp
    # Adjoint rotations through quadratic order, with a common step on
    # either side and independent products of generators in both frames.
    zero = sp.zeros(3)

    def generator(seed):
        i, j, k = ((seed*l+l**2) % 13-6 for l in (2, 3, 5))
        return sp.Matrix([[0, -k, j], [k, 0, -i], [-j, i, 0]])

    def jet(xs):
        a, b = zero, zero
        for x in xs:
            a, b = a+x, b+a*x+x*x/2
        return a, b

    for seed in range(1, 13):
        w, x, y, z, extra = [generator(seed+k) for k in range(5)]
        first, second = [w, x], [y, z]
        left = [generator(seed-k) for k in range(3)]
        right = [-generator(seed+k) for k in range(7, 3, -1)]
        curl = w+x-z-y
        for a, b in (([], []), ([extra], []), ([], [-extra])):
            f, g = a+first+b, a+second+b
            for reverse in (False, True):
                if reverse:
                    f, g = ([-t for t in reversed(e)] for e in (f, g))
                d, e = jet(f)
                h, i = jet(g)
                test('curl', d-h == (-curl if reverse else curl))
                test('unitarity', d.T+d == zero and e+e.T+d.T*d == zero)
                dl, el = jet(left+f+right)
                hl, il = jet(left+g+right)
                test('frame cancellation', dl-hl == d-h)
                test('quadratic cost', el-il == e-i+sum(left, zero)*(d-h)
                     +(d-h)*sum(right, zero))
                test('relative path', jet(f+[-t for t in reversed(g)])[0] == d-h)


def scales():
    for k in range(1, 32):
        H = 2**k
        for beta in (H**12, (2*H)**12-1):
            d2 = F(H**5, beta)
            test('chart', beta*d2*d2 <= F(1, H**2))
            test('error', beta*H**4*d2**2+H**6*d2 <= 2*H**2)
            test('lower ball', beta*d2/H == H**4)
    for alpha in (F(1, 4096), F(1, 1000), F(1, 96)):
        for epsilon in (alpha/2, alpha, 3*alpha/2):
            power = 4*alpha-2*epsilon
            test('cost', power > max(0, 4*alpha-F(1, 12)))
        test('endpoint', 4*alpha-2*(2*alpha) == 0)


if __name__ == '__main__':
    repetitions()
    projection()
    paths()
    scales()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
