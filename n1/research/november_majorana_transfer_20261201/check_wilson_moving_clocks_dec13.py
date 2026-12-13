"""Exact diagnostics for the variation of the signed Wilson time fit."""
from fractions import Fraction as F
import sympy as sp

count = 0


def check(value):
    global count
    assert value
    count += 1


z, mu, x = sp.symbols('z mu x', nonzero=True)
y, m = x**2/z**2, z**4*mu
R = sp.Rational
# Through the first correction in the scaled table of the roots theorem.
C2 = R(9, 2)+R(63, 8)*y
U1 = (-R(9, 2)*m-R(1377, 8))*y
V1 = -R(9, 4)*m-R(189, 8)+(-R(207, 16)*m-R(16767, 32))*y
U2 = 18+R(549, 4)*y
V2 = 9+R(603, 8)*y
quotient = z**(-4)*(U1*V2-U2*V1)/(C2*V2)
determinant = z**(-9)*C2*V2
expr = mu+R(21, 2)/z**4+x**2*(R(9, 4)*mu/z**2+R(1347, 8)/z**6)
check(sp.simplify(quotient.series(x, 0, 4).removeO()-expr) == 0)
check(sp.expand(determinant.series(x, 0, 4).removeO()
                -R(81, 2)/z**9-R(6561, 16)*x**2/z**11) == 0)
for k in range(1, 10):
    check(sp.diff(expr.subs(x, 0), z, k)
          == R(21, 2)*(-1)**k*sp.factorial(k+3)/6/z**(k+4))
difference = (expr.subs(z, 1)-expr.subs(z, 1+x))/2
for fixed in (-R(21, 2), -R(21, 4)*(1+(1+x)**(-4))):
    expansion = difference.subs(mu, fixed).series(x, 0, 4).removeO()
    check(sp.expand(expansion-21*x+R(105, 2)*x**2-R(1173, 2)*x**3) == 0)
check(F(7, 4)*F(1, 4) == F(7, 16))
for t in range(3, 85):
    for j in range(1, 2*t+1):
        r = F(t+j, t)
        gap = F(21, 4)*(1-r**-4)
        center = -F(21, 4)*(1+r**-4)
        check(4*F(j, t)*r**-5 <= 1-r**-4 <= 4*F(j, t))
        check(center+F(21, 2) == gap)
        check(center+F(21, 2)*r**-4 == -gap)
        for value in (center, F(-21, 2), F(-9, 2), F(-13), F(1, 3)):
            u = value+F(21, 2)
            v = value+F(21, 2)*r**-4
            check(max(abs(u), abs(v)) == gap+abs(value-center))
            check((u-v)/2 == gap)
        # The linear truncated fit has an exact balancing mass.
        a, b = 1+F(9, 4*t*t), 1+F(9, 4*t*t)/r**2
        c = F(21, 2)+F(1347, 8*t*t)
        d = F(21, 2)*r**-4+F(1347, 8*t*t)*r**-6
        mass = -(c+d)/(a+b)
        check(a*mass+c == -(b*mass+d))
        check(a*mass+c == gap+F(1, t*t)*(F(9, 8)*mass*(1-r**-2)
                                           +F(1347, 16)*(1-r**-6)))
print(count, "exact assertions")
