"""Issue #305. Exact finite checks of the reflected end calculations.
Li Botao, operator. OpenAI Codex GPT-6.
"""
from collections import Counter
from fractions import Fraction as Q
from math import comb
from sympy import I, Matrix, Rational, expand, diag, eye, zeros

hits = Counter()


def verify(label, test):
    if not test:
        raise AssertionError(label)
    hits[label] += 1


def inverse(a):
    return a.applyfunc(expand).inv(method='DM').applyfunc(expand)


def same(left, right):
    return (left-right).applyfunc(expand) == zeros(left.rows, left.cols)


def norm2(column):
    return expand((column.adjoint()*column)[0, 0])


def example(n):
    t = Matrix([[1, I], [Rational(1, n), 2]]) / 4
    a = Matrix([[1, I/n], [-I/n, -1]]) / 2
    b = (a+I*t*t.adjoint()).applyfunc(expand)
    return diag(t, t), zeros(2).row_join(b).col_join(b.adjoint().row_join(zeros(2)))


for n in range(2, 5):
    t, b = example(n)
    f, g = example(n+1)
    x = Matrix([1, I, -1, n*I])
    verify('hermitian lift', b == b.adjoint() and b*g != g*b)
    verify('two imaginary parts', norm2(t.adjoint()*x)**2 <= norm2(x)*norm2(b*x))
    verify('lower left order', same((t.adjoint()*inverse(b)*t)[2:, :2],
                                     t[:2, :2].adjoint()*inverse(b[:2, 2:])*t[:2, :2]))
    u = Rational(1, n)
    plus = inverse(b-I*u*eye(4))
    minus = inverse(b+I*u*eye(4))
    v = inverse(b**2+u**2*eye(4))
    reg = b*v+u*u*b*v*v
    verify('partial fractions', same(reg, (plus+minus)/2+u*(plus**2-minus**2)/(4*I)))
    verify('spectral residual', same(inverse(b)-reg, u**4*inverse(b)*v*v))
    s = diag(1, 1+u, 1, 1+u)
    for z in (I*u, -I*u):
        r, a = inverse(b-z*eye(4)), inverse(g-z*eye(4))
        verify('neumann order', same(s*r*s.inv(),
                                     inverse(eye(4)+r*(s*b*s.inv()-b))*r))
        for p in (1, 2):
            lhs = t.adjoint()*r**p*t-f.adjoint()*a**p*f
            rhs = t.adjoint()*r**p*(t-f)+(t-f).adjoint()*a**p*f
            for j in range(1, p+1):
                rhs += t.adjoint()*r**j*s*s.inv()*(g-b)*a**(p+1-j)*f
            verify('weighted subtraction', same(lhs, rhs))

for den in range(1, 66):
    u = Q(1, den)
    n = den-(den % 2 == 0)
    verify('odd degree', n % 2 == 1 and Q(1, 3) <= n*u <= 1)
    for m in range(17):
        x = Q(m, 8)
        h = x/4
        y = h*h
        # sine(n alpha)/(n sin alpha) by real polynomial expansion
        val = sum((-1)**j*comb(n, 2*j+1)*y**j*(1-y)**((n-2*j-1)//2)
                  for j in range((n+1)//2))/n
        verify('rational polynomial', abs(val) <= 1)
        if x <= u:
            verify('retained band', val**4 >= Q(1, 16))
        if x:
            verify('band tail', val**4 <= (12*u/x)**4)

for d in range(1, 31):
    q = Q(1, 2**d)
    beta = q**-8
    length = q**-5
    verify('lowest rank', length*(q**2)**4 == length/beta == q**3)
    verify('two scale lengths', 1/length <= q*q <= q <= 1)
    verify('end change', 1/(beta*q**5) == q**3)
    verify('loss reciprocal', 1/(q*q*length) == q**3)
    cost = Q(0)
    depths = Q(0)
    for j in range(2*d+1):
        u = q*q*2**j
        cost += min(1, (q/u)**4)*u**3
        depths += 1/u
        for l in (u, u*Q(4, 3), 2*u):
            verify('dyadic residual', q**4/(l*(l*l+q*q)**2) <= min(1, (q/u)**4)/u)
    verify('geometric trace', cost <= 3*q**3)
    verify('end depth sum', depths/beta <= 2*q**6)
    for j in range(25):
        verify('dimension factor', Q(2)**(-8*j)*2**j*2**(4*j) == Q(1, 8)**j)

print(dict(hits))
print('PASS', sum(hits.values()))
