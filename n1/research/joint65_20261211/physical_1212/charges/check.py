"""Finite algebra in §§2, 5–7. Run with python3 -I -B check.py."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random

import sympy as s

totals = Counter()


def eq(group, left, right):
    delta = left - right
    if isinstance(delta, s.MatrixBase):
        assert delta.applyfunc(s.expand) == s.zeros(*delta.shape), (group, delta)
    else:
        assert s.simplify(delta) == 0, (group, delta)
    totals[group] += 1


X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -s.I], [s.I, 0]])
Z = s.diag(1, -1)
kron = s.kronecker_product
G = [kron(Z, s.eye(2))] + [kron(-Y, p) for p in [X, Y, Z]]
F = [kron(X, s.eye(2))] + [kron(Y, p) for p in [X, Y, Z]]
CW = kron(X, s.I*Y)
CO = kron(-Z, s.I*Y)
RW, RO = -CW*G[0], CO*F[0]
A = kron(X+Z, s.eye(2))
U = A/s.sqrt(2)
probe = -A/2
eq('transport', U.T*U, s.eye(4))
eq('transport', U.det(), 1)
eq('transport', U.T*CO*U, -CW)
eq('transport', U.T*RO*U, RW)
eq('transport', probe.T*probe, s.eye(4)/2)
eq('transport', RO*probe.conjugate(), probe*RW)
for w, o in zip(G, F):
    eq('spin', U.T*o*U, w)
    eq('covariance', A*w*CW*A.T, -2*o*CO)
    eq('link', A.T*CO*o*probe, CW*w)
    eq('bracket', 4*probe.T*CO*o*probe, -2*CW*w)
    eq('stress', -A.T*CO*o*A/4, CW*w/2)
    eq('action', A.T*CO*o*A/2, -CW*w)
    eq('stress jump', -G[0]*CW*CW*w, G[0]*w)
    eq('stress jump', -F[0]*CO*CO*o, F[0]*o)
for i, j in combinations(range(4), 2):
    w, o = G[i]*G[j], F[i]*F[j]
    eq('shift', 2*o*probe, -A*w)
    for g, f in zip(G, F):
        eq('current', probe.T*CO*o*f*A, CW*w*g)


def pf(M):
    """Exact first-row expansion on all subsets."""
    assert M == -M.T
    rows = M.tolist()

    @lru_cache(None)
    def minor(ids):
        if not ids:
            return 1
        return sum((-1)**(j+1)*rows[ids[0]][ids[j]] *
                   minor(ids[1:j]+ids[j+1:])
                   for j in range(1, len(ids)) if rows[ids[0]][ids[j]])

    return minor(tuple(range(M.rows)))


B = s.diag(A, A, A)
eq('Berezin', B.det(), 64)
rng = Random(211212)
for nullity in [0, 2, 4, 6, 12]:
    rank = 12-nullity
    D = s.zeros(12)
    for i in range(0, rank, 2):
        D[i, i+1], D[i+1, i] = i+1, -i-1
    for n in range(0, 13, 2):
        # Saturate each null slot first. Extra rows sit in nonzero pairs.
        rows = list(range(rank, 12))+list(range(rank))
        H = s.eye(12)[rows[:n], :]
        if n > 0:
            H = (s.eye(n)+s.Matrix(n, n, lambda i, j:
                  rng.randrange(-2, 3) if i > j else 0))*H
        M = D.row_join(H.T).col_join((-H).row_join(s.zeros(n)))
        change = s.diag(B, s.eye(n))
        observed = pf(M)
        eq('source', pf(change.T*M*change), 64*observed)
        eq('saturation', int(observed != 0), int(n >= nullity))

r, t, x, u = s.symbols('r t x u', positive=True)
for coefficient, multiplicity in [(3, 1), (6, 2)]:
    angular = coefficient*(4*s.pi)**2/(2*s.pi)**6
    mu = angular*s.integrate(r**3*(x-r)**3/3, (r, 0, x))
    eq('spectral', mu, multiplicity*x**7/(560*s.pi**4))
    eq('spectral', s.integrate(s.diff(mu, x)*s.exp(-t*x), (x, 0, s.oo)),
       multiplicity*9/(s.pi**4*t**7))
    eq('spectral', angular*s.integrate(r**3*s.exp(-r*t), (r, 0, s.oo)) *
       s.integrate(u**2*s.exp(-u*t), (u, 0, s.oo)),
       multiplicity*9/(s.pi**4*t**7))
for k in range(1, 21):
    power = s.Integer(8)**(k-1)
    eq('radii', 3*sum(8**j for j in range(k-1))-power/2,
       -(power+6)/14)
    # The two sampled support radii in (2) have a strict gap.
    eq('support', int(2*(k+1)*(2-1) > k), 1)

print(dict(totals))
print('passed', sum(totals.values()))
