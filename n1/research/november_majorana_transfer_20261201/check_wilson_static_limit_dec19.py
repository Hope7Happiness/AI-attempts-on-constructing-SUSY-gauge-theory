"""Exact finite checks for the three signed Wilson static limit notes.

Li Botao, operator. OpenAI Codex GPT-6 /root. Requires SymPy.
No simulation of the Majorana integral or of the infinite-volume limit.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

from sympy import (I, Matrix, Poly, Rational, cancel, diag, eye, kronecker_product, simplify,
                   symbols, zeros)

hits = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError((label, hits[label]))
    hits[label] += 1


def square(column):
    return (column.H * column)[0]


def haar_forces():
    # Haar on SU(2) is uniform on the real quaternion sphere.
    q = symbols("q0:4", real=True)
    t = Matrix(q[1:])
    velocities = [Matrix([-t[i]/2]).col_join(
        (q[0]*eye(3)[:, i]+eye(3)[:, i].cross(t))/2) for i in range(3)]

    def deriv(i, f):
        return sum(v*f.diff(x) for v, x in zip(velocities[i], q))

    def haar(f):
        value = 0
        for powers, coef in Poly(cancel(f), *q).terms():
            if any(k % 2 for k in powers):
                continue
            weight = Rational(1, factorial(sum(powers)//2+1))
            for k in powers:
                weight *= Rational(factorial(k), 4**(k//2)*factorial(k//2))
            value += weight*coef
        return value.expand()

    check("Haar", haar(q[0]**2) == Rational(1, 4))
    check("Haar", haar(q[1]**2*q[2]**2) == Rational(1, 24))
    h = Rational(1, 7)
    scalar = 2+q[0]
    v = scalar**2
    b = Matrix([cancel(h*deriv(i, v)/v) for i in range(3)])
    db = Matrix(3, 3, lambda i, j: deriv(i, b[j]))
    for sign in (-1, 1):
        z = scalar*Matrix([1+sign*q[0]+I*q[2], q[1]-I*sign*q[3],
                           -1+q[2]+q[3]+I*q[1]])
        pz = [z.applyfunc(lambda f: h*deriv(i, f)) for i in range(3)]
        dot = Matrix([sum(pz[i][i] for i in range(3))])
        cross = sum((eye(3)[:, i].cross(pz[i]) for i in range(3)), zeros(3, 1))
        dotb = Matrix([cancel(b.dot(z))])
        crossb = b.cross(z).applyfunc(cancel)
        lhs = (square(dot+dotb)-square(dot)
               -square(cross+crossb)+square(cross))
        rhs = h*(z.H*(db.trace()*eye(3)-db-db.T)*z)[0]
        check("weighted dot minus cross", haar(v*(lhs-rhs)) == 0)
        check("nonzero divergence", haar(v*rhs) != 0)
        kinetic = ((dot.H*dotb+dotb.H*dot)[0]
                   -(cross.H*crossb+crossb.H*cross)[0])
        check("kinetic dot minus cross", haar(kinetic-rhs) == 0)
        for i in range(3):
            delta = square(pz[i]+b[i]*z)-square(pz[i])
            check("triplet creation", haar(v*(delta+h*db[i, i]*square(z))) == 0)


def concentrated_symbols():
    # A weight h at a fixed nonzero momentum need not be negligible
    # after rescaling. Its real mixed contribution cancels in the difference.
    for n in range(1, 10):
        p = I*Matrix([2*n-1, n+3, -n])
        b = Matrix([2-n, 1, n*n])
        u = Matrix([I+n, 3-I*n, 1-2*I])
        f = p.dot(u).conjugate()*b.dot(u)
        g = (p.cross(u).H*b.cross(u))[0]
        check("complementary pairing", (f-g+(f-g).conjugate()).expand() == 0)
        check("complementary square", (p.dot(u).conjugate()*p.dot(u)
              +square(p.cross(u))-square(p)*square(u)).expand() == 0)
        h = Q(1, 3**n)
        check("second moment alone", h*1**4/h == 1)


def transfer():
    # T_out V(A) = W(B_out A B_in^{-1}) T_in, with rectangular row.
    for n in range(1, 10):
        b1 = Matrix([[2+n, 1], [1, 2]])
        b2 = Matrix([[3, 1, 1], [1, n+2, -1], [1, -1, 4]])
        k1 = diag(1, Rational(1, 2))
        k2 = diag(Rational(1, 2), 1, Rational(1, 3))
        a = Matrix([[n, -1], [1, n], [2, 1]])
        v = k2.inv()*a*k1
        t1, t2 = k1*b1*k1, k2*b2*k2
        w = k2*b2*a*b1.inv()*k1.inv()
        check("one step", t2*v == w*t1)
        check("order sensitive", t2*v != k2*a*k1.inv()*t1)
    # Modal equations and their branch at the decreasing multiplier.
    r = symbols("r", positive=True)
    energy = (1-r)**2/r
    force = (1-r*r)/(2*r)
    check("canonical step", simplify(1-force+energy/2-r) == 0)
    check("force step", simplify(r*(force+energy/2)-force+energy/2) == 0)
    for i in range(1, 20):
        for j in range(i, 20):
            u, s = Q(i, 20), Q(j, 20)
            check("spectral exclusion", (1-u)**2*s >= (1-s)**2*u)
            check("positive pairing", (1-u*u)*s >= (1-s*s)*u)
    for m, a, b, k in product((4, 11, 29), (3, 7), (1, 5), (0, 2)):
        output = [Q(a, 4), Q(1, 7), Q(1, 3)]
        inputs = [Q(b, 3), Q(3, 5)]
        zo = sum(x**m for x in output)
        zi = sum(x**m for x in inputs)
        for x, y in product(output, inputs):
            t = Q(2, 3)
            if x/y > t:
                check("weighted tail", y**m/zi*(x/y)**k <=
                      t**(k-m)*(zo/zi)*(x**m/zo))


def flat_geometry():
    # Quaternion product at the four edges through quadratic order.
    theta = symbols("theta", real=True)
    for a, b, c, d in product(range(3), repeat=4):
        vectors = [eye(3)[:, i]*s for i, s in zip((a, b, c, d), (1, 1, -1, -1))]
        real = 1
        imag = zeros(3, 1)
        for u in vectors:
            w = 1-theta**2*square(u)/8
            t = theta*u/2
            real, imag = real*w-imag.dot(t), w*imag+real*t+imag.cross(t)
        curl = sum(vectors, zeros(3, 1))
        check("plaquette Hessian", (1-real).expand().coeff(theta, 2) == square(curl)/8)
    # Squared curl at general phases. The transverse eigenvalues agree.
    for angles in product(range(4), repeat=3):
        z = Matrix([(1+I*k)/(1-I*k)-1 for k in angles]).applyfunc(cancel)
        curl = Matrix.hstack(*(z.cross(eye(3)[:, i]) for i in range(3)))
        hess = (curl.H*curl).applyfunc(cancel)
        check("transverse plane", (hess-square(z)*eye(3)+z*z.H).applyfunc(cancel)
              == zeros(3))
        check("longitudinal kernel", (hess*z).applyfunc(cancel) == zeros(3, 1))
    for n in (1, 2, 5):
        # Exact full-rank principal block on three parallel bonds. Use a
        # polynomial with no constant term and a positive transverse band.
        size = 6*n+4
        lap = zeros(size)
        for i in range(size):
            lap[i, i] = 2
            lap[i, (i-1) % size] = lap[i, (i+1) % size] = -1
        kernel = lap**n
        sites = [0, 2*n+1, 4*n+2]
        check("separated responses", kernel.extract(sites, sites) ==
              comb(2*n, n)*eye(3))


def shell_compression():
    # Four interior samples, unrestricted shell bit, two Fock components.
    # The interior restriction does not respect the reflection projection.
    tensor = kronecker_product
    v, w = Matrix([1, 1, 1, 1]), Matrix([-3, -1, 1, 3])
    low = v*v.T/4+w*w.T/20
    region = diag(1, 1, 0, 0)
    c = Rational(1, 20)
    gram = Matrix.hstack(v, w)
    check("interior Gram", (gram.T*(region-c*eye(4))*gram).is_positive_definite)
    flip = Matrix([[0, 1], [1, 0]])
    reflection = tensor(eye(4)[:, ::-1], flip, diag(1, -1))
    physical = (eye(16)+reflection)/2
    compression = physical*tensor(low, eye(4))
    cut = tensor(region, eye(4))
    check("projection", compression.T == compression == compression**2)
    check("projection", physical*compression == compression)
    check("no middle projection", physical*cut != cut*physical)
    # Positive kinetic square root and detached Fock square root.
    k = tensor(eye(4)+v*v.T/4+w*w.T/5, eye(2)+flip/2, eye(2))
    f0 = tensor(eye(4), diag(Matrix([[3, 1], [1, 2]]), Matrix([[3, -1], [-1, 2]])))
    g0 = f0*k
    # Work in a nonorthonormal basis of the entire compression.
    basis = Matrix.hstack(*compression.columnspace())
    check("interior range", tensor(low, eye(4))*g0*basis == g0*basis)
    check("Gram with shell", (basis.T*g0.T*(cut-c*eye(16))*g0*basis).is_positive_definite)
    for j in range(1, 5):
        shell = diag(*[1+((i+j) % 4) for i in range(4) for _ in range(2)])
        shell = diag(shell, shell[::-1, ::-1])
        # A nondiagonal Fock perturbation preserving simultaneous reflection.
        row = eye(16)+tensor(diag(1, 2, -2, -1), eye(2), flip)
        f = (f0*f0+row.T*row)/2
        b = shell*f
        check("invariant", physical*b == b*physical)
        check("noncommuting", b*compression != compression*b)
        check("Fock order", f*f0 != f0*f)
        check("shell before kinetic", (basis.T*k*(2*b-f0*cut*f0)*k*basis).is_positive_definite)
        check("physical congruence", (basis.T*(2*k*b*k-c*g0.T*g0)*basis).is_positive_definite)


def matrix_clip():
    for j in range(1, 8):
        for a in (Matrix([[1, j, 0], [0, 1, 2], [0, 0, j-1]]),
                  Matrix([j, 1, j-2, 3, 1, 2, -1, -2, j])):
            d = Matrix(a.rows, a.cols, lambda i, k: (1+i)*(k-j))
            r = (eye(a.cols)+a.H*a).inv()
            u = a*r
            du = d*r-u*(d.H*a+a.H*d)*r
            check("clip derivative", du == (eye(a.rows)-u*a.H)*d*r-u*d.H*u)
            check("clip bound", (eye(a.cols)-4*u.H*u).is_positive_semidefinite)
            check("clip readout", u.H*a == eye(a.cols)-r)


if __name__ == "__main__":
    haar_forces()
    concentrated_symbols()
    transfer()
    flat_geometry()
    matrix_clip()
    shell_compression()
    for name, count in sorted(hits.items()):
        print(f"{name}: {count}")
    print(f"Static energy limit: {sum(hits.values())} exact assertions")
