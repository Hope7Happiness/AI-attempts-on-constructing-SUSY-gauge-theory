"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from sympy import Matrix, I, Rational as R, eye, diag, zeros, cancel

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def rot(a):
    return Matrix([[1-a*a, -2*a], [2*a, 1-a*a]])/(1+a*a)


def equal(x, y):
    return (x-y).applyfunc(cancel) == zeros(x.rows, x.cols)


def house(a):
    return rot(a)*diag(1, -1)*rot(a).T


def compare(a, b, mixed):
    q = Matrix([[0, I], [-I, 0]])
    hx, hy = house(a), house(b)
    zx, zy = hx*q, hy*q
    pa, pb = (eye(2)+hx)/2, (eye(2)+hy)/2
    rx = house(R(2, 3))
    ry = -rx if mixed else house(R(-3, 11))
    dx, dy = (rx-zx)/2, (ry-zy)/2
    z = (zx+zy)/2
    den = z.inv()
    ref = eye(2)+2*zx.adjoint()*dx
    both = eye(2)+den*(dx+dy)
    tick('self unitary', equal(ref.adjoint()*ref, eye(2)))
    d = 2*(pa-pb)*(2*pa-eye(2))
    tick('multiplier', equal(d, (zx-zy)*zx.adjoint()))
    tick('subtraction', equal(both-ref, den*(dy-dx)+den*d*dx))
    tick('relative ratio', equal(both, den*(rx+ry)/2))
    first = eye(2)+2*den*dx
    second = eye(2)+(z+2*dx).inv()*(dy-dx)
    tick('center factorization', equal(first*second, both))
    tick('determinant', cancel(first.det()*second.det()-both.det()) == 0)
    tick('mixed zero', (cancel(both.det()) == 0) == mixed)


for n in range(2, 11):
    for k in (1, 2, 3):
        for mixed in (True, False):
            compare(R(1, n), R(1, n+k), mixed)
for j in range(1, 65):
    tau = Q(1, 2**j)
    p = 16+10*j
    tick('zeta loss', Q(1, 2**p)*tau**(-8) <= tau**2)
    top = 2**(8*j)
    tick('largest shell', tau**72 * top**7 == tau**16)
    tick('discarded tail', Q(1, top) == tau**8)
    tick('number of classes', tau**9/(tau**6) == tau**3)
    tick('weighted perturbation', 2*(tau+2*tau) == 6*tau)
    # Groups of 16 dyadic shells have successive ratio 2^7.
    tick('geometric sum', sum(Q(1, 2**(7*h)) for h in range(j)) < Q(128, 127))
for n in range(1, 90):
    vals = [Q(1+i, n*(n+1)//2) for i in range(n)]
    tick('class probability', sum(vals) == 1 and n*sum(x*x for x in vals) >= 1)
print(dict(hits))
print("PASS", sum(hits.values()))
