"""Finite exact tests of the ordered square-root integral and current costs."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from sympy import Matrix, Rational, diag, eye

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, checks[label]))
    checks[label] += 1


for j in range(1025):
    h = F(j, 1024)
    d = 1-h**8+2*h**6*(1-h**2)+4*(1-h**4)**2
    check("variance", 0 <= d <= 5*(1-h**4))
    check("difference", 5*(1-h**4)-d == h**4*(3-2*h**2-h**4))
    a = 1-h
    k = F(3, 2)*(1-h*h)+9*a*a
    check("frame", k == 3*a+F(15, 2)*a*a <= F(21, 2)*a)
    check("log cost", k <= 6*(a+a*a/2+a**3/3))
    for d0 in range(-3, 4):
        check("spectrum", F(3, 2)*(1-h*h)+d0**2*a**2 <= k)
l = F(999, 1000)
check("physical cap", 120/l**3+160/l <= 288)
check("relative coefficient", F(21, 8)*(F(22, 7))**2 < 72)

# For fixed S and three possible S' use exact spectral projections.
# The conditional second moment in these fixtures need not commute with B.
for t, j in product((1, 2, 4), (1, 2, 3, 4)):
    q = Matrix([[1-j*j, -2*j], [2*j, 1-j*j]])/(1+j*j)
    S = diag(t, t+1)
    M = eye(2)-diag(0, 1)
    output = eye(2)-M
    laws = [(Rational(1, 5), q, t+1, t+2),
            (Rational(2, 5), q.T, t, t+3),
            (Rational(2, 5), eye(2), t, t)]
    diff = Matrix.zeros(2)
    moment = Matrix.zeros(2)
    for probability, R, a, b in laws:
        V = R*diag(a, b)*R.T
        A = V**2-S**2
        I = Matrix.zeros(2)
        for r, P in ((a, R*M*R.T), (b, R*output*R.T)):
            for s, T in ((t, M), (t+1, output)):
                I += P*A*T/(r+s)
        check("Sylvester", I == V-S)
        D = V.inv()-S.inv()
        check("inverse order", D == -V.inv()*I*S.inv())
        diff += probability*D.T*D
        moment += probability*A.T*A
    Z = Matrix.zeros(2)
    for r, P in ((t, M), (t+1, output)):
        for s, T in ((t, M), (t+1, output)):
            Z += P*moment*T/(r*s*(r+s))
    check("integrated square", S*Z+Z*S == S.inv()*moment*S.inv())
    margin = Z/(2*t**3)-diff
    check("Cauchy", min(margin.diagonal()) >= 0 and margin.det() >= 0)
    for d0, d1 in product(range(1, 5), repeat=2):
        M0 = diag(d0, d1)
        Z0 = M0*S.inv()**3/2
        check("commuting integral", S*Z0+Z0*S == S.inv()*M0*S.inv())

print(dict(checks))
print('Wilson smeared frame:', sum(checks.values()), 'exact checks passed')
