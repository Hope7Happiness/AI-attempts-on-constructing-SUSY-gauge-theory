"""Exact Fourier-polynomial current, static weights and transverse tests."""
from collections import Counter
from itertools import product
from sympy import Matrix, I, diag, eye, zeros, kronecker_product

counts = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    counts[key] += 1


def scalar(z):
    return z[0, 0].expand()


def real(z):
    return z.as_real_imag()[0]


def imaginary(z):
    return z.as_real_imag()[1]


def orders():
    # Test on a buffered trigonometric core with no frequency wrap.
    size = 9
    momentum = diag(*range(-size//2+1, size//2+1))
    step = zeros(size)
    for i in range(size-1):
        step[i+1, i] = 1
    f = (step + step.T)/2
    g = (step - step.T)/(2*I)
    j = kronecker_product(momentum, eye(2))
    c = j*j
    def derivative(a):
        return I*(j*a-a*j)
    def average(a, v):
        return scalar(v.H*a*v)
    p = kronecker_product(eye(size), Matrix([[3, I], [-I, 2]]))
    x, y = kronecker_product(f, eye(2)), kronecker_product(g, eye(2))
    seen = set()
    for n in range(1, 12):
        u = Matrix([0]*6+[1, I*n, 2, -I, 1+n, 2-I*n]+[0]*6)
        a = (kronecker_product(step, Matrix([[1, I*n], [0, n]])) +
             kronecker_product(step.T, Matrix([[0, 1], [-I, 1]])) +
             kronecker_product(eye(size), Matrix([[n, I], [0, 1]])))
        da = derivative(a)
        z = (a.H*da-da.H*a)/(2*I)
        first = 2*real(average(a.H*(c*a-a*c), u))
        second = 2*average(da.H*da, u)+4*real(average(z*j, u))
        check("matrix current order", first == second)
        left = 2*imaginary(average((c*x-x*c).H*p*y, u))
        right = 4*real(average(p*y*derivative(x)*j, u))
        check("imaginary sign", left == right)
        seen.add(left)
    check("nonzero current", any(v != 0 for v in seen))


def directions():
    vectors = [Matrix([int(i == j) for i in range(3)]) for j in range(3)]
    def generator(v):
        return Matrix.hstack(*(v.cross(w) for w in vectors))
    for x, y, den in ((3, 4, 5), (-4, 3, 5), (5, 12, 13)):
        rot = Matrix([[x, y, 0], [-y, x, 0], [0, 0, den]])/den
        table = Matrix.hstack(*[(generator(v)*rot).reshape(9, 1) for v in vectors])
        check("adjoint metric", table.T*table == 2*eye(3))
        for v in product(range(-3, 4), repeat=3):
            a = Matrix(v)
            check("one-form reconstruction", table.T*(table*a)/2 == a)


def hessian():
    for phases in product((1, -1, I, -I), repeat=3):
        d = Matrix([i-1 for i in phases])
        z = (d.H*d)[0].expand()
        h = (z*eye(3)-d*d.H).applyfunc(lambda x: x.expand())
        check("longitudinal", (h*d).applyfunc(lambda x: x.expand()) == zeros(3, 1))
        check("transverse", (h*h-z*h).applyfunc(lambda x: x.expand()) == zeros(3))
        v = (h*Matrix([1, I, 2])).applyfunc(lambda x: x.expand())
        residual = v
        for k in range(1, 10):
            residual = ((eye(3)-h/12)*residual).applyfunc(lambda x: x.expand())
            check("geometric polynomial", residual == (1-z/12)**k*v)
            check("positive iteration", 0 <= (1-z/12)**k <= 1)


if __name__ == "__main__":
    orders()
    directions()
    hessian()
    print(dict(counts))
    print("PASS", sum(counts.values()))
