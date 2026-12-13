"""Exact expansion of the full spatially integrated Wilson clover fit."""
from math import prod
from itertools import product
import sympy as s

count = 0


def check(value):
    global count
    assert value
    count += 1


def equal(a, b):
    check(s.cancel(a-b) == 0)


r, A, B, mu, y = s.symbols("r A B mu y")
# A,B are fourth and sixth angular sums. Compute the spherical law
# independently by the Gaussian radial factor, including mixed moments.
x = s.symbols("x:3")


def odd(n):
    return prod(range(1, 2*n+1, 2))


def average(poly):
    total = 0
    for powers, coefficient in s.Poly(poly, *x).terms():
        if any(j % 2 for j in powers):
            continue
        total += coefficient*s.Rational(prod(odd(j//2) for j in powers),
                                        odd(1+sum(powers)//2))
    return s.expand(total)


fourth = sum(i**4 for i in x)
sixth = sum(i**6 for i in x)
equal(average(fourth), s.Rational(3, 5))
equal(average(sixth), s.Rational(3, 7))
equal(average(fourth**2), s.Rational(41, 105))
for n in range(10):
    equal(average(sum(j*j for j in x)**n), 1)
    equal(average(x[0]**(2*n)), s.Rational(1, 2*n+1))
    equal(average(x[0]**(2*n+1)), 0)


def integrate(f):
    pol = s.Poly(f, A, B)
    result = sum(v*average(fourth**a*sixth**b)
                 for (a, b), v in pol.terms())
    return s.expand(s.Rational(3, 2)*sum(
        v*s.factorial(k[0])/2**(k[0]+1)
        for k, v in s.Poly(result, r).terms()))


def linear(f):
    return s.expand(f).coeff(y, 0)+y*s.expand(f).coeff(y, 1)


Q, R, U = r**2, A*r**4, B*r**6
eps = -(Q**2+R)/(24*r)
shift = (Q**2+R)/8
eta = -U/48-Q*R/12-Q**3/16
a = mu+shift+y*eta
E = 2*Q+y*(Q**2/4+R/12)
M = 2*Q-y*(Q**2/4+5*R/12)
sg = r+y*(eps+r**3/6)
sf = r+y*(4*eps+r**3/6)
D = 2*r+y*(5*eps+4*r**3/3)
scale = 1+y*(-5*eps-5*Q/6-5*eps/r)
equal(linear(scale*(1+y*Q/2)*sg*sf), Q*(1-5*y*eps))
equal(linear(sg*(1+y*Q/2)+sf*(1+y*Q/2)), D)
equal(linear(D-sg-sf), y*r**3)
equal(linear((r+y*eps)**2/2+y*r**4/24), Q/2-y*R/24)
equal(linear((r+4*y*eps)**2/2+y*r**4/24),
      Q/2-y*R/6-y*Q**2/8)

# Direct cosine expansion at integer triples using h^2=y.
for ijk in product(range(-3, 4), repeat=3):
    if not any(ijk):
        continue
    q, q4, q6 = (sum(j**k for j in ijk) for k in (2, 4, 6))
    W = [s.Rational(j*j, 2)*y-s.Rational(j**4, 24)*y*y
         +s.Rational(j**6, 720)*y**3 for j in ijk]
    H = 2*sum(W)
    b = 1+H/2+mu*y*y
    S = sum(2*j-j*j for j in W)
    v = s.expand((b*b-1-S)/2)
    equal(v.coeff(y, 0), 0)
    equal(v.coeff(y, 1), 0)
    equal(v.coeff(y, 2), mu+s.Rational(q*q+q4, 8))
    equal(v.coeff(y, 3)-s.Rational(q, 2)*v.coeff(y, 2),
          -s.Rational(q6, 48)-s.Rational(q*q4, 12)-s.Rational(q**3, 16))
    el = s.expand((1+H/4)*sum((1-j/2)*(H-2*j) for j in W))
    mg = s.expand(sum((1-W[i]/2)*(1-W[j]/2)*2*(W[i]+W[j])
                      for i, j in ((0, 1), (0, 2), (1, 2))))
    equal(el.coeff(y, 1), 2*q)
    equal(mg.coeff(y, 1), 2*q)
    equal(el.coeff(y, 2), s.Rational(q*q, 4)+s.Rational(q4, 12))
    equal(mg.coeff(y, 2), -s.Rational(q*q, 4)-s.Rational(5*q4, 12))


def jet(f):
    p = linear(f*scale)
    return integrate(p.coeff(y, 0))+y*integrate(p.coeff(y, 1))


n = (a*(M-E), -a*E, (E+M)*sf+2*M*sg, E*sf+M*sg)
c1, e1, c2, e2 = map(jet, n)
u1, v1, u2, v2 = (jet(f*D) for f in n)
for value, num, den in (
        (c1, -y*(36*mu+765), 40),
        (e1, -120*mu-540-y*(174*mu+4275), 160),
        (c2, 36+63*y, 8), (e2, 36+81*y, 16),
        (u1, -y*(36*mu+1377), 8),
        (v1, -72*mu-756-y*(414*mu+16767), 32),
        (u2, 72+549*y, 4), (v2, 72+603*y, 8)):
    equal(value*den, num)
delta = linear(c2*v2-y**3*c1*v1)
num = linear(u1*v2-u2*v1)
ratio = mu+s.Rational(21, 2)+y*(18*mu+1347)/8
equal(16*delta, 648+6561*y)
equal(linear(delta*ratio), num)
equal(linear(2*v2-u2-s.Rational(3, 2)*y*v2), 0)
equal(linear(ratio.subs(mu, -s.Rational(21, 2)-s.Rational(579, 4)*y)), 0)

h, m = s.symbols("h m")


def fit(z, mass):
    return mass+21*z**4/2+9*mass*z*z/4+1347*z**6/8


def order_six(e):
    return s.series(e, h, 0, 7).removeO()


for j in (0, 1, 2, 3, 5, 7):
    z = h/(1+j*h)
    equal(order_six(fit(z, mu*h**4)-fit(h, mu*h**4)),
          -42*j*h**5+105*j*j*h**6)
    root = -21*h**4/2-579*h**6/4
    equal(order_six(fit(z, root)), -42*j*h**5+105*j*j*h**6)
    midpoint = (root-21*z**4/2-579*z**6/4)/2
    equal(2*order_six(fit(h, midpoint)), 42*j*h**5-105*j*j*h**6)
    equal(order_six(fit(h, midpoint)+fit(z, midpoint)), 0)
print("Wilson signed root exact checks passed:", count)
