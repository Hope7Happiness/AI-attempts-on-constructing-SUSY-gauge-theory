"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from sympy import Matrix, Rational as R, I, eye, diag, zeros, cancel, sqrt, expand

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def equal(x, y):
    return (x-y).applyfunc(cancel) == zeros(x.rows, x.cols)


gamma = diag(1, -1)
for a in (R(1, 2), R(3, 7), R(1, 17), R(5, 12)):
    u = Matrix([[1-a*a, 2*a], [-2*a, 1-a*a]])/(1+a*a)
    k = u*diag(R(-3, 5), R(12, 13))*u.T
    f = u*diag(R(4, 5), R(5, 13))*u.T
    row = u*diag(sqrt(R(4, 5)), sqrt(R(5, 13)))
    tick('boundary square', equal(row*row.adjoint(), f))
    z = k+I*f
    tick('unitary', equal(z.adjoint()*z, eye(2)))
    b = gamma+z
    x = b.inv()
    w = row.adjoint()*x*row
    for h in (0, 1, 2, 4, 7, 96):
        m = R(1, 2**h)
        y = (1+m)*gamma+(1-m)*z
        wm = (1-m)*row.adjoint()*y.inv()*row
        tick('resolvent difference', equal(w-wm, 2*m*row.adjoint()*x*gamma*y.inv()*row))
        tick('order', equal(w-wm, 2*m*row.adjoint()*x*y.inv()*gamma*row) == (m == 1))
        tick('circle', equal(y.adjoint()*y, 4*m*m*eye(2)+(1-m*m)*b.adjoint()*b))
        tick('two lists', expand((y.adjoint()*y).det()-y.det()*y.det().conjugate()) == 0)
        tick('absorption', equal(wm-wm.adjoint(), -2*I*wm.adjoint()*wm))
for t in (4, 11, 24, 32, 135, 210):
    for i in range(500):
        for j in (0, 1, 5, 24, 216):
            eps = Q(1, 8)
            left = 2**min(i, t)
            tick('large rank comparison', (left > Q(2)**((t+j)//8)) <=
                 (8*i > t+j))
            tick('retained exponential', -t-j+2*eps*(t+j) <= -Q(t+j, 2))
        if 8*i > t:
            tick('weighted summation', (1+i)**1 <= (16*(Q(i)-Q(t,16)))**8)
        if 2*i > t:
            tick('slot cost', 2+max(i-t, 0) <= 4*(Q(i)-Q(t, 4)))
for n in (4, 6, 8, 16, 32, 96, 288, 864, 2592, 7776):
    for k in range(2, 400):
        if k*k <= n:
            tick('small length volume', k**3*(1+n.bit_length()) <= n**3)
        else:
            tick('large length logs', n.bit_length() <= 2*k.bit_length())
for c in (1, 3, 17, 4096):
    for j in range(3, 112):
        t = 2**j
        k = t//(2*c*(1+j))
        if k >= 2:
            tick('mass cutoff', c*k*(1+k.bit_length()) <= t)
            tick('transfer fraction', 4*c*(1+j)*k >= t)
print(dict(hits))
print("PASS", sum(hits.values()))
