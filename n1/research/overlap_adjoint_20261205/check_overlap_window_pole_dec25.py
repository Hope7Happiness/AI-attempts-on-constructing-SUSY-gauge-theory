"""Exact finite tests for window_pole, window_gauge, window_step and window_bands.

OpenAI Codex GPT-6 /root under Li Botao, 25 December 2026 UTC.
The finite examples do not prove analytic estimates for the gauge average.
"""
from collections import Counter
from itertools import product
import sympy as sp

counts = Counter()


def equal(name, left, right):
    if left != right:
        raise ArithmeticError((name, left, right))
    counts[name] += 1


def reject(name, actual, wrong):
    if actual == wrong:
        raise ArithmeticError(("missed control", name, actual))
    counts["reject " + name] += 1


def linear(A, ops):
    return [sum((A[i, j]*x for j, x in enumerate(ops)), sp.zeros(ops[0].rows))
            for i in range(A.rows)]


def fock():
    # Ordered wedge with bit zero first. One line in each chirality.
    e, one = sp.eye(16), sp.eye(4)
    create = []
    for i in range(4):
        x = sp.zeros(16)
        for j in range(16):
            if (j >> i) & 1 == 0:
                x[j | (1 << i), j] = (-1)**(j % (1 << i)).bit_count()
        create.append(x)
    remove = [x.H for x in create]
    X = [create[1], -create[0], remove[2], remove[3]]
    plus, minus = sp.diag(1, 1, 0, 0), sp.diag(0, 0, 1, 1)
    J = sp.Matrix([[0, 1], [-1, 0]])
    spin = sp.diag(J, J)
    C = -spin*(plus-minus)
    bra = e[:, 3].H
    B = X[0]*X[1]-X[2]*X[3]
    for i, j in product(range(4), repeat=2):
        equal("CAR", X[i]*X[j].H+X[j].H*X[i], int(i == j)*e)
    for i in range(4):
        equal("bra", bra*X[i].H, sp.zeros(1, 16))
        reject("bra adjoint", bra*X[i], sp.zeros(1, 16))
        equal("mass commutator", B*X[i].H-X[i].H*B, linear(C, X)[i])
    # Real and genuinely complex paired rotations of the two occupied columns.
    for v, U in product((1, 2, 4, 7), (sp.eye(2), J,
                                        sp.diag(sp.I, -sp.I),
                                        sp.Matrix([[3, 4*sp.I], [4*sp.I, 3]])/5)):
        c, s = sp.Rational(9-v*v, 9+v*v), sp.Rational(6*v, 9+v*v)
        frame = (c*sp.eye(2)).col_join(s*U)
        H = frame*frame.H
        basis = linear(frame.T, create)
        ket = basis[0]*basis[1]*e[:, 0]
        Y = [x+y for x, y in zip(linear(one-H, remove), linear(H*spin, create))]
        M = -((one-H)*minus+H*plus)
        N = one+M
        for i, (m, n) in enumerate(zip(linear(M, X),
                                      linear(N*C.inv(), [x.H for x in X]))):
            equal("annihilator", m+n, -Y[i])
            equal("filled line", (m+n)*ket, sp.zeros(16, 1))
        vacuum = (bra*ket)[0]
        equal("line overlap", vacuum, c*c)
        equal("zero mass trace", (bra*B*ket)[0], 0)

        def read(state):
            return sp.Matrix(4, 4, lambda i, j:
                             (bra*X[i]*X[j]*state)[0]/vacuum)*C

        K = read(ket)
        dK = read(B*ket)
        equal("MK=N", M*K, N)
        equal("circle", K, (plus*H+minus*(one-H)).inv()-one)
        equal("mass derivative", dK, -K*K)
        equal("inverse derivative", -K.inv()*dK*K.inv(), one)
        reject("mass sign", dK, K*K)


def clifford():
    i = sp.I
    pauli = [sp.Matrix([[0, 1], [1, 0]]),
             sp.Matrix([[0, -i], [i, 0]]), sp.diag(1, -1)]
    X = [i*s for s in pauli]
    T = [sp.Matrix(3, 3, lambda r, t:
                   i*sp.trace(X[r]*(x*X[t]-X[t]*x))/2) for x in X]
    equal("adjoint squares", sum((v*v for v in T), sp.zeros(3)), 8*sp.eye(3))
    top = [sp.eye(2)]+[-i*s for s in pauli]
    gamma = [sp.zeros(2).row_join(q).col_join(q.H.row_join(sp.zeros(2))) for q in top]
    for a, b in product(range(4), repeat=2):
        equal("Clifford", gamma[a]*gamma[b]+gamma[b]*gamma[a], 2*int(a == b)*sp.eye(4))
    vertices = [i*sp.kronecker_product(g, c)/2 for g, c in product(gamma, T)]
    def bubble(A):
        k = sp.kronecker_product(A, sp.eye(3))
        return -sum((v*k*v for v in vertices), sp.zeros(12))

    scalar = bubble(4*sp.eye(4))
    equal("mass trace", scalar, 32*sp.eye(12))
    for axis in range(4):
        w = sp.symbols("w0:4", real=True)
        g = gamma[axis]
        slash = sum((t*p for t, p in zip(w, gamma)), sp.zeros(4))
        derivative = bubble(-2*i*(g-2*w[axis]*slash))
        angle = sp.expand(sp.trace(scalar+2*i*sp.kronecker_product(g, sp.eye(3))
                                   *derivative)/12)
        equal("angular integrand", angle, 16+32*w[axis]**2)
        angular_mean = angle.subs(w[axis]**2, sp.Rational(1, 4))
        equal("shell", sp.cancel(angular_mean*2*sp.pi**2/(2*sp.pi)**4),
              3/sp.pi**2)
        reject("vacuum half trace", angular_mean, 12)

        # Arbitrary matrix residues in the two derivatives of the inverse.
        U = sp.Matrix(4, 4, lambda r, s: 2-3*r+s+i*r*s)
        V = sp.Matrix(4, 4, lambda r, s: r*r+s-i*(s+1))
        K, Km = -2*i*g, 4*sp.eye(4)
        change = -K*U*K
        dm = -Km*U*K-K*V*K-K*U*Km
        equal("amputation", sp.expand(sp.trace(dm/4-i*g*change/2)),
              sp.expand(sp.trace(V+2*i*g*U)))
        for left, right in ((U, V), (V, U)):
            residue = (left*Km+Km*right)/4-i*g*(left*K+K*right)/2
            equal("external factors", sp.expand(sp.trace(residue)), 0)
def elimination():
    # Two transverse fine coordinates, one relative root and two coarse bonds.
    # The last fine coordinate maps to the coarse gradient g. Rotate both
    # transverse coordinates into the two bond directions before elimination.
    for seed in range(1, 13):
        H = sp.Matrix([[seed+4, 1], [1, seed*seed+1]])
        g = sp.Matrix([seed, 1])
        Q = sp.Matrix([[seed-1, 2], [3, -seed]]).row_join(g)
        K = sp.diag(H, 0)
        alpha = sp.Rational(seed+3, 5)
        precision = K+alpha*Q.T*Q
        S = precision.inv()
        B = alpha*sp.eye(2)+g*g.T
        cross = -alpha*Q.T
        full = precision.row_join(cross).col_join(cross.T.row_join(B))
        covariance = full.inv()
        coarse = B-cross.T*S*cross
        equal("Schur", covariance[3:, 3:], coarse.inv())
        equal("longitudinal", (coarse-g*g.T)*g, sp.zeros(2, 1))
        equal("transverse", covariance[:2, :2], H.inv())
        A = -S*cross
        Z = sp.eye(3).row_join(-A)
        equal("conditional", Z*covariance*Z.T, S)
        equal("independent", Z*covariance[:, 3:], sp.zeros(3, 2))
        reject("missing noise", covariance[:3, :3], S)


def bands():
    # The singular heights of a centered skew matrix with two paired lines.
    J = sp.Matrix([[0, 1], [-1, 0]])
    T = sp.diag(sp.I, -sp.I)
    U = (3*sp.eye(2)+4*J)/5
    A = sp.diag(sp.Rational(4, 3)*U, sp.Rational(12, 5)*T)
    mix = sp.Matrix([[3, 4], [-4, 3]])/5
    W = sp.kronecker_product(mix, sp.eye(2))
    heights = [sp.Rational(3, 5), sp.Rational(5, 13)]
    one = sp.eye(4)
    for a, q in product((sp.Rational(1, 4), sp.Rational(2, 5)),
                        (sp.Rational(2, 7), sp.Rational(1, 3))):
        raw = q*W*A*W.T
        sign = sp.diag(1, 1, -1, -1)
        R = sp.zeros(4).row_join(sp.I*raw).col_join(
            (-sp.I*raw.H).row_join(sp.zeros(4)))
        equal("Hermitian", R, R.H)
        numer = a*a*(R**2+q*q*sp.eye(8))
        f = R*numer*(numer+q*q*sp.eye(8)).inv()
        # w(v)=1/(1+v²) at v=c/a.
        factors = [a*a/(a*a+c*c) for c in heights]
        low = q*W*A*sp.diag(factors[0]*sp.eye(2), factors[1]*sp.eye(2))*W.T
        equal("height", (f[:4, 4:]-sp.I*low).applyfunc(sp.expand), sp.zeros(4))
        high = raw-low
        for phi in (sp.diag(one, sign), sp.diag(sign, one), sp.diag(sign, sign)):
            def sq(M):
                delta = phi*M-M*phi
                return sp.expand(sp.trace(delta*delta.H))
            # sup |f'| ≤ 9/8 for f(t)=t z/(1+z), z proportional to t²+q².
            equal("commutator", sq(f) <= sp.Rational(81, 64)*sq(R), True)
        for r, s in product((0, 2), repeat=2):
            def pair(B, D):
                b, d = B[r:r+2, s:s+2], D[r:r+2, s:s+2]
                return (b*d.H)[0, 0]
            ordered = sp.expand(pair(low, high))
            reject("real part only", ordered, sp.re(ordered))
            all_terms = sum(pair(B, D) for B, D in product((low, high), repeat=2))
            equal("assignments", sp.expand(all_terms),
                  sp.expand(raw[r:r+2, s:s+2].det()))


if __name__ == "__main__":
    fock()
    clifford()
    elimination()
    bands()
    print("PASS", dict(sorted(counts.items())))
