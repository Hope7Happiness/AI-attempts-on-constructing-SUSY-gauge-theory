"""Finite exact checks for the hard derivatives and the weighted jet estimate."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import sympy as sp

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def matrices():
    # H(t)=R(t) diag(a+u*t,-b-v*t) R(t)^T. At zero R'=K.
    # S uses the positive pair. Verify inverse and Sylvester differentials.
    K = sp.Matrix([[0, -1], [1, 0]])
    E = sp.eye(2)
    for a, b in product(range(1, 8), repeat=2):
        H, S = sp.diag(a, -b), sp.diag(a, b)
        T = S.inv()
        op = lambda M: sp.kronecker_product(M, E)+sp.kronecker_product(E, M)
        B = op(S).inv()
        J = sp.kronecker_product(K, E)+sp.kronecker_product(E, K)
        for u, v in [(-2, 5), (0, 0), (7, 1)]:
            DH = K*H-H*K+sp.diag(u, -v)
            DS = K*S-S*K+sp.diag(u, v)
            DT = K*T-T*K-T*sp.diag(u, v)*T
            DB = J*B-B*J-B*op(sp.diag(u, v))*B
            check(B*(DH*H+H*DH).vec() == DS.vec())
            check(-T*DS*T == DT)
            check(-B*op(DS)*B == DB)
            check(DH*T+H*DT == K*H*T-H*T*K)
            check((H*T)**2 == E)


def ideals():
    # Left circle subgroup with Xx=-s and Xs=x.
    x, s, y = sp.symbols("x s y")
    for k in range(1, 5):
        q = [y*y*x**(2*k)]
        for _ in range(2*k+1):
            q.append(sp.expand(-s*q[-1].diff(x)+x*q[-1].diff(s)))
        # Last derivative is a linear combination, earlier ones are independent.
        coeff = sp.Poly(x*sp.prod(x*x+4*i*i for i in range(1, k+1)), x)
        check(sp.expand(sum(coeff.nth(j)*t for j, t in enumerate(q))) == 0)
        check(sp.Matrix([[t.coeff(s, j).subs({x: 1, y: 1}) for t in q[:-1]]
                         for j in range(2*k+1)]).det() != 0)
        check(q[2*k].subs({x: 0, s: 1}) == y*y*factorial(2*k))
        check(all(t.subs({x: 0, s: 1}) == 0 for t in q[:2*k]))
        check(all(t.subs(y, 0) == 0 for t in q))


def balls():
    # Average of a nonnegative translated monomial over an interval.
    for k, m, t in product(range(1, 7), range(-10, 11), range(1, 10)):
        a, r = F(m, 10), F(1, t)
        coeff = [comb(2*k, j)*a**(2*k-j) for j in range(2*k+1)]
        avg = ((a+r)**(2*k+1)-(a-r)**(2*k+1))/(2*r*(2*k+1))
        check(avg == sum(coeff[j]*r**j/(j+1) for j in range(0, 2*k+1, 2)))
        check(avg >= r**(2*k)/(2*k+1))
        check(avg*sum(comb(2*k, j) for j in range(2*k+1))*(2*k+1)
              >= r**(2*k)*max(map(abs, coeff)))
    for d, L, e in product([1, 3, 6, 720, 3*240*96**4//81],
                            range(17), range(1, 15)):
        eps = F(1, e)
        eta = eps/(d+L+1)
        check(0 < eta < 1 and eta*(d+L) < eps)
        check(eta*(d+L+1) == eps)
    # epsilon=1/2, rho=t^2. Vary both hard integrals separately.
    for n, j, k in product(range(1, 60), range(10), range(1, 11)):
        t = F(1, n)
        for a, b in product((t**3, (t**3+t*t)/2, t*t), repeat=2):
            ratio = (j*a)**2/(k*b)
            check(t**4*F(j*j, k) <= ratio <= t*F(j*j, k))


if __name__ == "__main__":
    matrices()
    ideals()
    balls()
    print("Overlap hard jets:", count, "exact assertions passed")
