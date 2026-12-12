"""Finite identities for the Majorana comparison and the local obstruction.

Python 3, SymPy. All checks are exact. No limiting argument is tested.
"""
from itertools import combinations
from sympy import I, Matrix, Rational, diag, eye, simplify, sqrt, symbols, zeros


def check_inverse():
    mass, x, b, s = symbols("m x B S")
    alpha, rho = (1+mass)/2, (1-mass)/2
    c = alpha**2+rho**2
    d, u = 2*alpha*rho/c, (alpha**2-rho**2)/c
    assert simplify(alpha*d-rho*u-rho) == 0
    assert simplify(d**2+u**2-1) == 0
    assert simplify(x**2-1-s**2-u**2*(x-b)**2
                    -d**2*(x-b)**2+1+b**2+s**2-2*b*x) == 0
    gamma4 = diag(1, 1, -1, -1)
    gamma1 = Matrix.vstack(Matrix.hstack(zeros(2), eye(2)),
                           Matrix.hstack(eye(2), zeros(2)))
    assert gamma4*gamma1+gamma1*gamma4 == zeros(4)
    for m in (Rational(1, 5), Rational(2, 3), 0):
        for cos_space, cos_time in ((-1, Rational(1, 4)), (Rational(3, 5), Rational(-1, 5))):
            sin_time = sqrt(1-cos_time**2)
            sin_space = sqrt(1-cos_space**2)
            B = 1-cos_space
            w = sqrt(1+B**2+sin_space**2-2*B*cos_time)
            gamma_term = I*(gamma4*sin_time+gamma1*sin_space)
            X = (B-cos_time)*eye(4)+gamma_term
            a, r, cc, dd, uu = [v.subs(mass, m) for v in (alpha, rho, c, d, u)]
            inverse = a/cc*eye(4)+r/cc*(uu*(cos_time-B)*eye(4)-gamma_term)/(w+dd*(B-cos_time))
            assert ((a*eye(4)+r*X/w)*inverse-eye(4)).applyfunc(simplify) == zeros(4)


def check_thermal():
    # Exact rational evaluation by the resolvent of the signed shift.
    q = Rational(2, 5)
    a, sh = (q+1/q)/2, (1/q-q)/2
    for n in (4, 6, 10):
        shift = zeros(n)
        for i in range(n-1):
            shift[i, i+1] = 1
        shift[n-1, 0] = -1
        inverse = (a*eye(n)-(shift+shift.T)/2).inv()
        time = (shift-shift.T)*inverse/2
        for s in range(1, n):
            assert inverse[0, s] == (q**s-q**(n-s))/sh/(1+q**n)
            assert time[0, s] == (q**s+q**(n-s))/(1+q**n)
        for sign in (-1, 1):
            kernel = Matrix(n//2, n//2, lambda t, s: time[0, t+s+1]+sign*sh*inverse[0, t+s+1])
            vector = Matrix([q**(i if sign == 1 else n//2-1-i) for i in range(n//2)])
            assert kernel == 2*q/(1+q**n)*vector*vector.T


def pfaffian(matrix):
    if not matrix.rows:
        return 1
    return sum((-1)**(j+1)*matrix[0, j]*pfaffian(matrix.extract(indices, indices))
               for j in range(1, matrix.rows)
               for indices in [[k for k in range(1, matrix.rows) if k != j]])


def check_minors():
    for k in range(1, 5):
        cross = Matrix(k, k, lambda i, j: (i+1)**j)
        reversed_cross = cross[::-1, :]
        matrix = Matrix.vstack(Matrix.hstack(zeros(k), reversed_cross),
                               Matrix.hstack(-reversed_cross.T, zeros(k)))
        assert pfaffian(matrix) == cross.det()
    base = Matrix(8, 8, lambda i, j: (3*i**2+7*j+2*i*j**2) % 19)
    matrix = base-base.T
    exterior = matrix[4:, 4:]
    assert pfaffian(exterior) != 0
    effective = matrix[:4, :4]-matrix[:4, 4:]*exterior.inv()*matrix[4:, :4]
    assert pfaffian(matrix) == pfaffian(exterior)*pfaffian(effective)
    for i, j in combinations(range(4), 2):
        indices = [i, j, 4, 5, 6, 7]
        assert pfaffian(matrix.extract(indices, indices)) == pfaffian(exterior)*effective[i, j]


def check_pulse():
    r = symbols("r", positive=True)
    u2 = 2*(r+1/r)-5
    assert simplify((2-r)*(2-1/r)+u2) == 0
    g0 = 1/(2*(1/r-r))
    assert simplify((5+u2)*g0-4*r*g0) == 1
    assert simplify((5+u2)*r**2-2*(r+r**3)) == 0
    # Finite signed time circle, two spin slots, one charged color.
    # Compute the polar integrand's second directional derivatives
    # using the Taylor coefficients of X and (X*X+u^2)^(-1).
    n = 6
    shift = zeros(n)
    for i in range(n-1):
        shift[i, i+1] = 1
    shift[n-1, 0] = -1
    X = diag(2*eye(n)-shift, 2*eye(n)-shift.T)
    mark = zeros(n)
    mark[2, 2] = 1
    E = diag(mark, mark)

    def at_zero(A):
        return (A[0, 0]+A[n, n])/2

    def second(v, a):
        first_gram = X.H*v+v.H*X
        second_gram = X.H*a+a.H*X+2*v.H*v
        return at_zero(a*G-2*v*G*first_gram*G
                       +X*G*(2*first_gram*G*first_gram-second_gram)*G)

    for u in (1, 2, 3):
        G = (X.H*X+u*u*eye(2*n)).inv()
        v1 = Matrix.vstack(Matrix.hstack(zeros(n), -I*mark),
                           Matrix.hstack(-I*mark, zeros(n)))
        v2 = Matrix.vstack(Matrix.hstack(zeros(n), mark),
                           Matrix.hstack(-mark, zeros(n)))
        derivative = at_zero(E*G-X*G*(X.H*E+E*X)*G)
        assert second(v2, E)-second(v1, -E) == 2*derivative
    kappa_bound = Rational(2, 9)**4/81
    t = kappa_bound/4
    assert t*kappa_bound/4-t*kappa_bound+t**2 == -t*kappa_bound/2


if __name__ == "__main__":
    check_inverse()
    check_thermal()
    check_minors()
    check_pulse()
    print("PASS exact inverse, thermal images, Wick reversal, skew minors and pulse Hessian")

