"""Issue 908. Exact algebra followed by a separate numerical regression."""
from collections import Counter
from itertools import combinations, product

import sympy as s

I, rt = s.I, s.sqrt(2)
K = s.kronecker_product
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -I], [I, 0]])
Z = s.diag(1, -1)
sigma = (X, Y, Z)
T = tuple(-I * a / 2 for a in sigma)
L = tuple(I*s.Matrix(x) for x in (
    [[0, 0, 0], [0, 0, -1], [0, 1, 0]],
    [[0, 0, 1], [0, 0, 0], [-1, 0, 0]],
    [[0, -1, 0], [1, 0, 0], [0, 0, 0]]))
up, dn = s.eye(2).columnspace()
cp, c0 = s.Matrix([1, I, 0])/rt, s.Matrix([0, 0, 1])
cm = cp.conjugate()
basis = s.Matrix.hstack(K(up, cp), K(dn, c0), K(up, cm),
                        K(dn, cp), K(up, c0), K(dn, cm))
J = K(I*Y, s.eye(3))
weyl = (s.eye(2), I*X, I*Y, I*Z)
gamma = tuple(s.Matrix.vstack(s.Matrix.hstack(s.zeros(2), g.H),
                              s.Matrix.hstack(g, s.zeros(2))) for g in weyl)
planes = tuple(combinations(range(4), 2))
frame = s.Matrix([[1, 1, 1, -1], [1, -1, 1, 1],
                  [1, 1, -1, 1], [1, -1, -1, -1]])/2
assert frame.T*frame == s.eye(4) and frame.det() == -1
lab_gamma = [sum((frame[j, k]*gamma[k] for k in range(4)), s.zeros(4))
             for j in range(4)]
assert (lab_gamma[0]*lab_gamma[1]*lab_gamma[2]*lab_gamma[3]).applyfunc(s.expand) == s.diag(1, 1, -1, -1)
spin_j = s.diag(I*Y, I*Y)
assert all(spin_j*g.conjugate() == g*spin_j for g in lab_gamma)
b, e, r, z, v, w = s.symbols("b e r z v w", real=True)


def block():
    W = 2*s.eye(6)-r*K(s.eye(2), L[2])+I*(
        (b+e)*K(X, L[0])+(b-e)*K(Y, L[1])+z*K(Z, L[2]))
    m = s.Matrix([[2-r+I*z, -I*rt*e, 0],
                  [-I*rt*e, 2, I*rt*b], [0, I*rt*b, 2+r-I*z]])
    m2 = m.xreplace({e: b, b: e, z: -z})
    assert s.simplify(basis.H*W*basis) == s.diag(m, m2)
    assert m2.det().subs({e: 0, r: 2, z: 0}) == 8*b*b
    R = basis[:, :3]*s.Matrix([1, I*v, w])
    S = basis[:, :3]*s.Matrix([1, -I*v, w])
    vn = rt*e/(2+2*b*b/(2+r))
    for a in (W*R, W.H*S):
        expr = a.subs({z: 0, w: rt*b*v/(2+r)}).subs(v, vn)
        assert s.simplify(expr - (2-r+rt*e*vn)*K(up, cp)) == s.zeros(6, 1)
    dr, dz = [s.simplify((S.H*W.diff(zeta)*R)[0]) for zeta in (r, z)]
    dm = s.simplify((S.H*K(I*Z, L[0])*J*R.conjugate())[0])
    assert (dr, dz, dm) == (w*w-1, I*(1-w*w), rt*v*(w-1))
    jac = s.diag(dr, dz/I, dm/2, -dm/2)
    assert s.simplify(jac.det()-(1-w*w)**2*v*v*(1-w)**2/2) == 0
    print("exact W blocks, right/left kernels and real transverse Jacobian OK")


def curvature():
    coef = frame*s.Matrix([[0, 0, -r], [b+e, 0, 0], [0, b-e, 0], [0, 0, z]])
    gen = [sum((coef[j, k]*T[k] for k in range(3)), s.zeros(2)) for j in range(4)]

    def quadratic(seq):
        # Coefficient of t² of the product of ordered exponentials.
        return sum((a*a/2 for a in seq), s.zeros(2)) + sum(
            (seq[j]*seq[k] for j, k in planes), s.zeros(2))

    fs = []
    for i, j in planes:
        loop = [-gen[i], -gen[j], gen[i], gen[j]]
        total = s.zeros(2)
        for k in range(4):
            seq = loop[k:]+loop[:k]
            total += quadratic(seq) - quadratic([-u for u in reversed(seq)])
        f = (total/8).applyfunc(s.expand)
        assert (f-gen[i]*gen[j]+gen[j]*gen[i]).applyfunc(s.expand) == s.zeros(2)
        fs.append(f)

    def plane(i, j):
        return sum(((frame[m, i]*frame[n, j]-frame[m, j]*frame[n, i])*f
                    for (m, n), f in zip(planes, fs)), s.zeros(2)).applyfunc(s.factor)

    assert plane(0, 1) == -r*(b+e)*T[1]
    assert plane(0, 2) == r*(b-e)*T[0]
    assert (plane(1, 2)-(b-e)*(b+e)*T[2]).applyfunc(s.expand) == s.zeros(2)
    for col in (s.Matrix([1, I*v, w]), s.Matrix([1, -I*v, w])):
        a = K(s.eye(2), s.Matrix([[0, 1, 0]]))*basis[:, :3]*col
        h = a.row_join(I*Y*a.conjugate())
        assert (h.H*h-s.eye(2)*(1-w)**2/2).applyfunc(s.expand) == s.zeros(2)
    print("exact four oriented leaves and electric spin Gram OK")


def supercurrent():
    for i, g in enumerate(gamma):
        for j, h in enumerate(gamma):
            assert g*h+h*g == (2 if i == j else 0)*s.eye(4)
    for j in (0, 2):
        cur = s.Matrix.vstack(*(s.Matrix.hstack(*(
            (gamma[a]*gamma[b_]*g)[2-j:4-j, j:j+2] for a, b_ in planes))
            for g in gamma))
        assert cur.rank() == 6
    # Rotate (e1+i e2) tensor up by SU(2) in the perpendicular frame.
    vecs = []
    for h in (s.eye(2), I*X, (s.eye(2)+I*Y)/rt, (s.eye(2)-I*Y)/rt):
        rot = h*(X+I*Y)*h.H
        wv = s.Matrix([s.trace(g*rot)/2 for g in sigma])
        vecs.append(K(wv, h*up))
    span = s.Matrix.hstack(*vecs)
    assert span.rank() == 4
    assert s.Matrix.hstack(*sigma)*span == s.zeros(2, 4)
    print("exact gamma ranks 6 + 6 and electric spin span 4 OK")


def projected_pair():
    a1, a2, a3, a4 = s.symbols('a1:5', real=True)
    q, h = a1+I*a2, a3+I*a4
    mat = s.Matrix([[q, h], [s.conjugate(h), -s.conjugate(q)]])
    square = a1*a1+a2*a2+a3*a3+a4*a4
    assert (mat.H*mat).applyfunc(s.expand) == square*s.eye(2)
    # Opposite Weyl pairing uses transpose in the original real colors.
    Vp = K(up, cp)
    pair = Vp.row_join(J*Vp.conjugate())
    mid = mat.H*(I*Y)
    cov = pair*mid*pair.T
    tr = s.Matrix(2, 2, lambda i, j: sum(cov[3*i+k, 3*j+k] for k in range(3)))
    assert (tr.H*tr).applyfunc(s.expand) == (a1*a1+a2*a2)*s.eye(2)
    assert (pair.H*pair) == s.eye(2)
    # The single centered radix expansion underlying each box in (33).
    for depth in (1, 2, 3):
        m = 3**depth
        shifts = Counter(sum(vv*3**j for j, vv in enumerate(digits))
                         for digits in product((-1, 0, 1), repeat=depth))
        assert shifts == Counter(range(-(m//2), 1+m//2))
    print("exact quartet norm, charge transpose, path trace and centered digits OK")


def regression(n):
    import numpy as np
    from scipy.linalg import expm
    from scipy.optimize import root

    def mat(arr):
        return np.array(arr.tolist(), dtype=complex)

    g = [mat(a_) for a_ in lab_gamma]
    f = np.array(frame.tolist(), dtype=float)
    ell = np.array([mat(m) for m in L])
    bd = np.array([mat(m) for m in T])
    ib = mat(basis)
    js = mat(J)
    t = np.pi/n
    bb, ee = .125, .04

    def links(param):
        rr, zz = param
        return f@np.array([[0, 0, -rr], [bb+ee, 0, 0], [0, bb-ee, 0], [0, 0, zz]])

    def wilson(param, sign):
        A = links(param)
        XX = 3*np.eye(12, dtype=complex)
        for j in range(4):
            U = np.exp(1j*sign*t)*expm(1j*t*(A[j]@ell.reshape(3, -1)).reshape(3, 3))
            XX -= (np.kron(np.eye(4)-g[j], U)+np.kron(np.eye(4)+g[j], U.conj().T))/2
        return XX

    def half(XX):
        lam, V = np.linalg.eigh(XX.conj().T@XX)
        assert min(lam) > .5
        D = (np.eye(XX.shape[0])+XX@(V/np.sqrt(lam))@V.conj().T)/2
        return D, (D-D.conj().T)/(1j*t)

    def sign_form(XX):
        ch = np.kron(np.diag([1, 1, -1, -1]), np.eye(3))
        H = ch@XX
        assert np.linalg.norm(H-H.conj().T) < 1e-13
        spec, vectors = np.linalg.eigh(H)
        return (np.eye(12)+ch@(vectors*np.sign(spec))@vectors.conj().T)/2

    def tune(param):
        _, Q = half(wilson(param, 1))
        M = ib.conj().T@Q[6:, :6]@ib
        val = M[0, 0]-M[0, 1:]@np.linalg.solve(M[1:, 1:], M[1:, 0])
        return val.real, val.imag

    par = root(tune, [2+ee*ee, 0.], tol=1e-11)
    assert np.linalg.norm(tune(par.x)) < 1e-10
    xp, xm = (wilson(par.x, sign) for sign in (1, -1))
    D, Q = half(xp)
    assert np.linalg.norm(sign_form(xp)-D) < 1e-12
    assert np.linalg.norm(sign_form(xm)-half(xm)[0]) < 1e-12
    F, sv, Rt = np.linalg.svd(Q[6:, :6])
    R, S = Rt.conj().T[:, -1], F[:, -1]
    assert sv[-1] < 1e-10 and sv[-2] > .005
    assert max(np.linalg.norm(D[:, :6]@R), np.linalg.norm(D[:, 6:]@S)) < 1e-10
    # Fourier block of the derivative under a cos(2 p x) perturbation.
    # Backward off-diagonal Wilson term uses the derivative at the reverse pair.
    from scipy.linalg import expm_frechet, block_diag
    XX = block_diag(xp, xm)
    dd = np.zeros_like(XX)
    for j in range(4):
        A = (links(par.x)[j]@ell.reshape(3, -1)).reshape(3, 3)
        dU = expm_frechet(1j*t*A, 1j*t*f[j, 3]*ell[0], compute_expm=False)
        df = (np.kron(np.eye(4)-g[j], dU)+np.kron(np.eye(4)+g[j], dU.conj().T))/4
        dd[:12, 12:] -= np.exp(-1j*t)*df
        dd[12:, :12] -= np.exp(1j*t)*df
    h = 1e-5
    dQ = (half(XX+h*dd)[1]-half(XX-h*dd)[1])/(2*h)
    off = abs(S.conj()@dQ[6:12, 12:18]@js@R.conj())
    assert off > .01
    U = [expm(-t*(a_@bd.reshape(3, -1)).reshape(2, 2)) for a_ in links(par.x)]
    E = np.zeros((2, 2), dtype=complex)
    for i, j in planes:
        leaf = [U[i], U[j], U[i].conj().T, U[j].conj().T]
        for k in range(4):
            loop = np.linalg.multi_dot(leaf[k:]+leaf[:k])
            E += (f[i, 0]*f[j, 1]-f[j, 0]*f[i, 1])*(loop-loop.conj().T)/8
    col = np.array([-2*np.trace(Tj@E)/t**2 for Tj in bd])
    assert np.linalg.norm(col-[0, -par.x[0]*(bb+ee), 0]) < .001
    RE = np.kron(np.eye(2), col)
    assert min(np.linalg.norm(RE@vec) for vec in (R, S)) > .1
    poles = []
    for eps in (1e-4, 1e-5, 1e-6):
        De, _ = half(wilson(par.x+[eps, 0], 1))
        Ke = np.linalg.inv(De)-np.eye(12)
        poles.append(eps*t*np.linalg.norm(RE@Ke[:6, 6:]@RE.conj().T, ord=2))
    assert min(poles) > .05 and max(poles)/min(poles) < 1.05
    print("numeric n=%d r=%.12g z=%.5g gap(Q)=%.6g harmonic=%.6g pole=%.6g" %
          (n, *par.x, sv[-2], off, poles[-1]))


if __name__ == "__main__":
    block()
    curvature()
    supercurrent()
    projected_pair()
    for side in (96, 288, 864):
        regression(side)
