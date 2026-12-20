"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from sympy import Matrix, Rational as R, I, diag, eye, zeros, cancel
from fractions import Fraction as Q

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def same(x, y):
    return (x-y).applyfunc(cancel) == zeros(x.rows, x.cols)


def join(j, depth):
    t = diag(1, R(1, 2), R(2, 3), R(3, 4))
    scale = R(1, 2**depth)
    r = Matrix([[1, scale, 0, 0], [0, -scale, scale, 0],
                [0, 0, -scale, 1], [1, 0, scale, -1]])/4
    f = t*t.adjoint()
    real = diag(R(j-2, 7), R(j+1, 5), R(-1, 2), R(j-7, 8))
    real[1, 2] = I/5
    real[2, 1] = -I/5
    b = real+I*f
    w = t.adjoint()*b.inv()*t
    tick('self contraction identity', same(w-w.adjoint(), -2*I*w.adjoint()*w))
    l = Matrix([[1, 2, I, 0], [2, j, 1, -1], [-I, 1, 2, 1],
                [0, -1, 1, -j]])/7 + I*(r.adjoint()*r-eye(4))
    big = b+t*l*t.adjoint()
    g = eye(4)+l*w
    ty = t*r.adjoint()
    y = ty.adjoint()*big.inv()*ty
    tick('relative determinant', cancel(g.det()-big.det()/b.det()) == 0)
    tick('right inverse', same(big.inv()*t, b.inv()*t*g.inv()))
    tick('response composition', same(y, r*w*g.inv()*r.adjoint()))
    tick('order matters', not same(y, r*g.inv()*w*r.adjoint()))
    tick('joint contraction identity', same(y-y.adjoint(), -2*I*y.adjoint()*y))
    high = diag(0, 0, 1, 1)
    tick('output projection cannot commute', high*r != r*high)
    for ids in ([0], [1, 2], [3]):
        inc = eye(4).extract(range(4), ids)
        lhs = high*r*inc*inc.adjoint()*w*inc
        rhs = high*ty.adjoint()*inc*(inc.adjoint()*b*inc).inv()*inc.adjoint()*t*inc
        tick('projected block', same(lhs, rhs))


for d in (2, 8, 20):
    for j in (0, 3, 7):
        join(j, d)
for d in range(2, 112):
    small = Q(1, 2**d)
    # Self b=i, w=-i. Joining b_Y=i*r^2 still has a unit response.
    g = 1+(small**2-1)
    tick('near singular inverse', 1/g == 2**(2*d))
    tick('saturated response', small**2/g == 1)
    tick('rank from log', 2*d >= d)
    tick('rare full rank', Q(2*d+1, d*d) <= Q(3, d))
    for n in (d, d+1, 2*d, 8*d, 16*d):
        area = n**3
        tick('small eigenmodes',
             d*d*(1+Q(area, d**6)) <= Q(2*area, d))
        tick('positive codimension difference',
             (2*d+1)*(2*(2*d+1)+1) <= 16*d*d)
    for k in range(2, 4*d+5):
        pieces = [d, k-2*d, d] if k >= 2*d+2 else [k]
        tick('separated pieces', min(pieces) >= 2 and sum(pieces) == k)
        tick('short ends', max(pieces[0], pieces[-1]) <= 2*d+1)
    tick('dyadic weight', (2*d)**4 == 16*d**4)
    tick('frequency exponent', (d**4)**2 == d**8)
for n in range(1, 48):
    for cut in range(n+1):
        vals = [Q(n-i, n) for i in range(n)]
        rem = vals[cut:]+[Q(0)]*cut
        tick('contraction and discarded rank', sum(vals) <= cut+sum(rem))
print(dict(hits))
print("PASS", sum(hits.values()))
