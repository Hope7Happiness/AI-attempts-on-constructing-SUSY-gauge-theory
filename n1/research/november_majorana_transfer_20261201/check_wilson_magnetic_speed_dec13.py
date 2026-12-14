"""Exact angular, Fourier and canonical diagnostics for #270."""
from collections import Counter
from itertools import product, combinations
from fractions import Fraction as F
from sympy import Matrix, I, eye, zeros, Rational, diag, kronecker_product

count = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError((label, count[label]))
    count[label] += 1


# Constant Fourier coefficients, no quadrature error.
def mul(x, y):
    out = Counter()
    for i, a in x.items():
        for j, b in y.items():
            out[i+j] += a*b
    return out


a = {-1: -1, 0: 2, 1: -1}
c2 = {-1: F(1, 4), 0: F(1, 2), 1: F(1, 4)}
moments = [c2[0], mul(c2, a)[0], mul(mul(c2, a), a)[0]]
check('Laurent', moments == [F(1, 2), F(1, 2), 1])
m0, m1, m2 = moments
check('lower', F(3, 2)*(2*m0*m2+2*m1**2)/8 == F(9, 32))
check('upper', F(3, 2)*2*m1*m0*14*2 == 21)
check('factor', F(2*3*2, 16) == F(3, 4) and F(2*3*4, 16) == F(3, 2))

for phases in product((1, -1, I, -I, (3+4*I)/5), repeat=3):
    v = Matrix([p-1 for p in phases])
    adj = lambda mat: mat.H.expand()
    z = (adj(v)*v)[0].expand()
    rows = []
    for i, j in combinations(range(3), 2):
        r = zeros(1, 3)
        r[0, i], r[0, j] = -v[j], v[i]
        rows.append(r)
        avg = ((1+phases[i])*(1+phases[j])*r/4).expand()
        check('longitudinal cancellation', (avg*v).expand() == zeros(1, 1))
        check('clover symbol', (avg*adj(avg))[0].expand() == (
            (abs(v[i])**2+abs(v[j])**2)*
            (1-abs(v[i])**2/4)*(1-abs(v[j])**2/4)).expand())
    curl = Matrix.vstack(*rows)
    k = (adj(curl)*curl).expand()
    check('transverse', k == (z*eye(3)-v*adj(v)).expand())
    check('energy', k.trace() == 2*z and (k*k).expand() == (z*k).expand())
    check('curl projection', (curl*k-z*curl).expand() == zeros(3))

# Two spatial-color labels, two spin entries each, full Fock space.
lower = Matrix([[0, 1], [0, 0]])
parity = diag(1, -1)
modes = [kronecker_product(*([parity]*j+[lower]+[eye(2)]*(3-j)))
         for j in range(4)]
sigma = [Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), parity]
eps = Matrix([[0, 1], [-1, 0]])
for seed in range(16):
    f = Matrix(3, 2, lambda i, j: (seed*7+i+j*i+3*j) % 9-4)
    annih = [zeros(16), zeros(16)]
    create = [zeros(16), zeros(16)]
    for i, site in product(range(3), range(2)):
        a = I*sigma[i]*f[i, site]
        for u, w in product(range(2), repeat=2):
            annih[u] += a[u, w]*modes[2*site+w]
            create[u] += (a*eps)[u, w]*modes[2*site+w].H
    check('spin pairing', create[0] == annih[1].H and create[1] == -annih[0].H)
    for order in (True, False):
        square = sum((b.H*b if order else b*b.H for b in create+annih), zeros(16))
        check('canonical orders', square.expand() == 2*(f.T*f).trace()*eye(16))

# One Fourier multiplier on a differentiated test mode.
for root in (3, 10, 17):
    for n, shift in product(range(-30, 31), range(-6, 7)):
        g = F(2, root)
        delta = F(2*((n+shift)**2-n**2), root**2)/g
        check('Leibniz', delta == F(shift**2, root)+2*F(n*shift, root))
print(dict(count))
print('Wilson magnetic speed:', sum(count.values()), 'exact checks passed')
