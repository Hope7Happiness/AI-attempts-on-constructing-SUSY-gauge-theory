"""Exact tests for time refitting on the full Wilson sheet."""
from collections import Counter
from itertools import product, permutations
from math import comb, factorial, prod

from sympy import Matrix, Rational as F, I, diag, eye, zeros, expand, kronecker_product as kron

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, checks[label]))
    checks[label] += 1


# The transverse polarization annihilates all magnetic components on
# the pi-face while exciting just the electric 02 component.
sx = Matrix([[0, 1], [1, 0]])
sy = Matrix([[0, -I], [I, 0]])
sz = diag(1, -1)
zero = zeros(2)
for q in (F(1, 8), F(1, 3), F(2, 3), F(5, 4), F(11, 3)):
    for sign in (-1, 1):
        phase = ((1+I*sign*q)/(1-I*sign*q)).expand(complex=True)
        phases = (-1, phase, 1)
        z = Matrix([p-1 for p in phases])
        v = Matrix([z[1].conjugate(), -z[0].conjugate(), 0])
        check('transverse', (z.H*v).expand() == zeros(1))
        for a, b in ((0, 1), (1, 2), (2, 0)):
            check('magnetic zero', expand((1+phases[a])*(1+phases[b]) *
                  (z[a]*v[b]-z[b]*v[a])) == 0)
        for i in range(3):
            check('electric isolate', (expand((1+phases[i])*v[i]) != 0)
                  == (i == 1))
    E = zero.row_join(sy).col_join(sy.row_join(zero))
    B = diag(sz*sx, sz*sx)
    for M, sigma in ((E, sy), (B, sz)):
        pos = M*(-q*sigma).col_join(eye(2))
        neg = M*(q*sigma).col_join(eye(2))
        check('two signs', pos.row_join(neg).rank() == 4)
        if M == E:
            check('electric spin', pos == sy.col_join(-q*eye(2)))
        else:
            check('magnetic spin', pos == (q*sx).col_join(-sx*sz))

# Shift twice to cancel the spectator and then differentiate with respect
# to the same clock. Use distinct integer log energies in a common base.
for n, seed in product(range(2, 6), range(4)):
    h = diag(*(2*i+seed for i in range(n)))
    A = Matrix(n, n, lambda i, j: (3*i+5*j+i*j+seed) % 7-3)
    X = Matrix(n, n, lambda i, j: (2*i-j+seed) % 5-1)
    for step in (0, 1, 3):
        T = diag(*(F(1, 2**(h[i, i]*step)) for i in range(n)))
        check('spectator', T*A*T.inv()*X == T*(A*(T.inv()*X*T))*T.inv())
    C = A
    for j in range(8):
        sheet = Matrix(n, n, lambda a, b: sum(
            (h[k, k]-h[a, a])**j*A[a, k]*X[k, b] for k in range(n)))
        check('ordered generator', C*X == sheet)
        C = C*h-h*C

# For the exponential, the derivative in its energy at zero reads the
# divided difference of a power of time. Confluent nodes included.
def dd(nodes, p):
    if len(nodes) == 1:
        return nodes[0]**p
    if nodes[0] == nodes[-1]:
        assert all(t == nodes[0] for t in nodes)
        j = len(nodes)-1
        return 0 if p < j else comb(p, j)*nodes[0]**(p-j)
    return (dd(nodes[1:], p)-dd(nodes[:-1], p))/(nodes[-1]-nodes[0])


for width in range(1, 7):
    for step in (0, 1, F(1, 23)):
        nodes = [F(1, 2)+step*(i//2) for i in range(width)]
        mat = Matrix(width, width, lambda i, j:
                     F((-1)**i, factorial(i))*dd(nodes[:j+1], i))
        check('Taylor determinant', mat.det() ==
              (-1)**(width*(width-1)//2)/prod(
                  (F(factorial(i)) for i in range(width)), start=F(1)))

# Exact distances to a multi-output span for rational discrete spectral
# nodes and several different orderings, including close time samples.
for nodes in permutations((F(0), F(1), F(3), F(301, 100))):
    F0 = Matrix(6, 4, lambda i, j: nodes[j]**i)
    J = Matrix(6, 4, lambda i, j: dd(nodes[:j+1], i))
    # Two output columns, mixed by a nonsingular common transformation.
    R = Matrix([[2, -1], [1, 3]])
    F0, J = kron(F0, R), kron(J, R)
    first, last = F0[:, :6], F0[:, 6:]
    proj = eye(12)-first*(first.T*first).inv()*first.T
    fit = proj*last
    prefactor = prod(nodes[-1]-t for t in nodes[:-1])
    check("refit", fit == prefactor*proj*J[:, 6:])
    check("nonzero distance", (fit.T*fit).det() > 0)
    delta = prod(nodes[j]-nodes[i] for j in range(4) for i in range(j))
    check("block determinant", (F0.T*F0).det() == delta**4*(J.T*J).det())
print(dict(checks))
print("Wilson full sheet transport:", sum(checks.values()), "exact checks passed")
