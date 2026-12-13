"""Finite checks of the site penalty and the dilated Wilson inverse."""
from fractions import Fraction as F
from itertools import product
import sympy as sp

count = 0


def check(value):
    global count
    assert value
    count += 1


# Two face paths with real adjoint links that are signed permutations.
# A list of Z2 rotations about the third color axis suffices on component one.
for N in range(3, 12):
    for eps, eta in product((-1, 1), repeat=2):
        sites = list(product(range(N), repeat=2))

        def move(x, mu, sign):
            y = list(x)
            y[mu] = (y[mu]+sign) % N
            return tuple(y)

        def transport(x, mu, sign):
            y = x if sign == 1 else move(x, mu, -1)
            angle = (y[0]*y[1]+y[1]) % 3 == mu
            return (-1 if angle else 1)*((eps, eta)[mu] if y[mu] == N-1 else 1)

        def z(x):
            return (3*x[0]+2*x[1]+1) % 7-3

        for i, j in product((-1, 1), repeat=2):
            for mu, k in ((0, 0), (0, i), (0, -i), (1, j), (1, -j)):
                a, penalty = 0, set()
                for x in sites:
                    r, s = move(x, 0, i), move(x, 1, j)
                    y = move(r, 1, j)
                    check(y == move(s, 0, i))
                    p = transport(x, 0, i)*transport(r, 1, j)
                    q = transport(x, 1, j)*transport(s, 0, i)
                    xp = move(x, mu, k)
                    if p != q:
                        for v in (xp, y):
                            for w in (x, r, s, y):
                                check(all(min((c-d) % N, (d-c) % N) <= 4
                                          for c, d in zip(v, w)))
                            penalty.add(v)
                    a += (p-q)*z(y)*z(xp)*(transport(x, mu, k) if k else 1)
                check(abs(a) <= 2*sum(z(v)**2 for v in penalty))

check(F(30, 120) == F(1, 4))
check(F(3, 4*127*2) > F(1, 512))
for i in range(1, 101):
    a = F(i, 200)
    for j in range(1, 30):
        b = F(j, 30)
        check(1-(1-b)*(1-a) >= b)
        check((1-(1-b)*(1-a)) <= 1)
        check((1-F(1, 2*j))**j >= F(1, 2))


def cheb(n, x, identity):
    p, q = identity, x
    for _ in range(n):
        p, q = q, 2*x*q-p
    return p


# T_n at the edge of the gap and the odd polynomial across the gap.
for b in (F(1, 2), F(1, 8), F(1, 128)):
    M = F(16)
    for n in range(1, 25):
        den = cheb(n, (M*M+b*b)/(M*M-b*b), 1)
        base = (M+b)/(M-b)
        check(den == (base**n+base**(-n))/2)
        for i in range(33):
            for x in (i*b/32, b+(M-b)*i/32):
                r = cheb(n, (M*M+b*b-2*x*x)/(M*M-b*b), 1)/den
                if x <= b:
                    check(0 <= 1-r <= n*x*x/(M*b))
                else:
                    check(abs(r) <= 1/den)
                check(abs(1-r) <= x*(2/b+n/M))

# Singular H_m and nonconstant positive q.  J is the direct sum of
# spin pairings. Test left vs right inverse before adjoining J.
J = sp.kronecker_product(sp.eye(3), sp.Matrix([[0, 1], [-1, 0]]))
X = sp.symbols('X')
zero, one = sp.zeros(3), sp.eye(3)
b, M = sp.Rational(1, 32), 16
for i in (-2, 0, 3):
    A = sp.Matrix([[0, 1, 0], [1, i, 0], [0, 0, 0]])
    q = sp.diag(0, sp.Rational(1, 2), 1)
    chi = sp.diag(-1, -1, 1)
    check(A.det() == 0 and q*A != A*q)
    for t in (0, sp.Rational(1, 7), 2):
        v = q+t*one
        W = A+sp.I*v
        skew = J*sp.kronecker_product(W, sp.eye(2))
        check(skew.T == -skew and W.det() != 0)
        check(((chi+sp.I*v).H*(chi+sp.I*v)-one-v**2).expand() == zero)
        Y = ((M*M+b*b)*one-2*W.H*W/(1+t)**2)/(M*M-b*b)
        Y2 = ((M*M+b*b)*one-2*W*W.H/(1+t)**2)/(M*M-b*b)
        check((Y-Y2).expand() != zero)
        for n in (1, 2, 3):
            den = cheb(n, (M*M+b*b)/(M*M-b*b), 1)
            f = cheb(n, (M*M+b*b-2*X**2)/(M*M-b*b), 1)/den
            p = sp.Poly(sp.cancel((1-f)/X), X)
            check(p.degree() == 2*n-1)
            check(all(i[0] % 2 for i in p.monoms()))
            Q = sum((p.nth(2*j+1)*(W.H*W)**j*W.H/(1+t)**(2*j+2)
                     for j in range(n)), zero)
            check((one-Q*W-cheb(n, Y, one)/den).expand() == zero)
            check((one-W*Q-cheb(n, Y2, one)/den).expand() == zero)

print(count, "exact assertions")
