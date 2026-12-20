"""Exact local algebra for the transported Wilson derivative comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

from sympy import I, Matrix, Poly, Rational, diag, symbols

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def entries():
    # The matrices mix the intermediate eigenstates. The two spectral
    # ratios must use the same input, also in the inner product.
    p = Matrix([[1, 2*I, 4], [2-I, 5, -2]])
    q = Matrix([[2*I, 3, 1], [-3, 2-I, 6]])
    path = Matrix([1, 2-I, 1+I])
    for n, a, b in product(range(2, 11), range(1, 5), range(1, 6)):
        sm = diag(*[Rational(z, n+a+1) for z in (a, b+1, a+3)])
        rm = diag(*[Rational(z, n+2*b+3) for z in (b, 2*b+1)])
        u = sm*path
        z = sm**2*path
        hp = rm*p*sm.inv()
        hm = rm.inv()*p*sm
        vb = rm.inv()*q*sm
        check("basis plus", (hp*z-rm*p*u).expand().is_zero_matrix)
        check("basis minus", (rm*hm*z-p*sm**2*u).expand().is_zero_matrix)
        check("basis force", (q*z-rm*vb*u).expand().is_zero_matrix)
        check("different ratios", rm*p != p*sm)
        v = p*u
        check("mixed derivative", (rm*v).dot(hm*z, hermitian=True)
              .expand() == (v.dot(v, hermitian=True)
              + (p.H*v).dot((sm**2-Matrix.eye(3))*u, hermitian=True)).expand())
        check("force pairing", (q*z).dot((hm-hp)*z, hermitian=True)
              .expand() == (vb*u).dot(p*sm**2*u-rm**2*p*u,
                                        hermitian=True).expand())
        t = Rational(4, 5)
        sq = lambda v: v.dot(v, hermitian=True).expand()
        y = hm*z
        check("complete square", sq(y-rm*v/t)
              == (sq(y)+sq(rm*v)/t**2
                  - 2*((rm*v).dot(y, hermitian=True)).as_real_imag()[0]/t).expand())


def gaussian_identity():
    # In this commuting model the right side of the integrated
    # difference is the Hessian term, including its sign.
    x = symbols("x0:3", real=True)
    z = Matrix([x[0]*x[1]+I*x[2]+1, x[1]**2-x[0]+2*I,
                (1-I)*x[0]*x[2]+x[1]])
    for rates in [(1, 1, 1), (1, 3, 2), (4, 2, 7)]:
        def integral(f):
            s = 0
            for powers, coeff in Poly(f.expand(), *x).terms():
                if any(i % 2 for i in powers):
                    continue
                for i, k in zip(powers, rates):
                    coeff *= Rational(factorial(i), (2*k)**(i//2)*factorial(i//2))
                s += coeff
            return s.expand()

        for h in [Rational(1, 3), Rational(1, 13), Rational(1, 29)]:
            b = Matrix([-h*k*y for k, y in zip(rates, x)])
            p = h*z.jacobian(x)
            dot = p.trace()
            cross = Matrix([p[(i+2) % 3, (i+1) % 3]-p[(i+1) % 3, (i+2) % 3]
                            for i in range(3)])
            def sq(w):
                return integral((w.H*w)[0])
            delta_dot = sq(Matrix([dot+b.dot(z)]))-sq(Matrix([dot]))
            delta_cross = sq(cross+b.cross(z))-sq(cross)
            correction = sum(h*h*(2*rates[i]-sum(rates))*sq(Matrix([z[i]]))
                             for i in range(3))
            check("Haar product rule model", delta_dot-delta_cross == correction)
            check("dot and cross", sq(Matrix([b.dot(z)]))+sq(b.cross(z))
                  == integral(b.dot(b)*(z.H*z)[0]))


def walk():
    for d in range(22):
        n = 4*(1+d)**2+d % 2
        check("path power", (n+1)**9 <= 7**9*(1+d)**20)
        check("telescoping", n*sum(range(1, n+1)) <= (n+1)**3)
        check("neighbor weights", (d+3)**5 <= 3**5*(d+1)**5)
    for i in range(100):
        s = F(i, 100)
        check("ratio residual", (1-s)**2*(1+s) <= 2*(1-s))
    for d in range(6):
        n = 4*(1+d)**2+d % 2
        for x in range(d+1):
            for y in range(d-x+1):
                z = d-x-y
                count = 0
                for a in range(x, n+1, 2):
                    for b in range(y, n-a+1, 2):
                        c = n-a-b
                        if c < z:
                            continue
                        count += (comb(n, a)*comb(n-a, b)*comb(a, (a+x)//2)
                                  *comb(b, (b+y)//2)*comb(c, (c+z)//2))
                check("endpoint probability", 100*count**2*(n+1)**3 >= 6**(2*n))
    for den in range(2, 96):
        t = F(den-1, den)
        check("gap sign", 1/t-t >= 2*(1-t))
        for n in range(3, 21):
            r = 1 + t
            check("power tail", t**(2*n)*r**2 <= t**(2-n)*r**n * (t*t)**n)


if __name__ == "__main__":
    entries()
    gaussian_identity()
    walk()
    print(dict(counts))
    print("PASS", sum(counts.values()))
