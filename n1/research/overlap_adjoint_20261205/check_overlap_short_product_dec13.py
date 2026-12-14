"""Rational spectral, rank and cutoff checks for the short overlap product."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod

from sympy import Matrix, Rational, diag, eye, zeros

checks = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError((name, checks[name]))
    checks[name] += 1


# Test ker D and its images. The final two circle coordinates mix
# and the null plane need not be aligned with the sites of the projection.
for seed, nullity in product(range(5), range(3)):
    v = Matrix([seed, 1, -2, seed+1])
    U = eye(4)-2*v*v.T/v.dot(v)
    raw = diag(*([0]*nullity+[1]*(2-nullity)), Matrix([[1, -2], [2, 1]])/5)
    D = U*raw*U.T
    basis = U[:, :nullity]
    check("circle", (2*D-eye(4)).T*(2*D-eye(4)) == eye(4))
    check("kernel", D*basis == zeros(4, nullity) and D.rank()+nullity == 4)
    for rows in ((0, 1), (1, 3), (0, 1, 3), (0, 1, 2, 3)):
        Q = eye(4)[list(rows), :]
        for root, x in product((0, Rational(1, 39)), (Rational(1, 5), 1, 17)):
            M = root**2*eye(4)+x*Q.T*Q
            L = D+(eye(4)-D)*M
            check("nullity", 4-L.rank() == nullity-(M*basis).rank())
            for w in product((0, 1), repeat=Q.rows):
                A = (root*eye(4)).col_join(diag(*w)*Q)
                on_kernel = A*basis
                wedge2 = (on_kernel.T*on_kernel).det()
                check("wedge", (wedge2 == 0) == (on_kernel.rank() < nullity))
                check("vanishing", L.det() or wedge2 == 0)
                if all(w):
                    check("positive weights", (wedge2 == 0) == (L.det() == 0))

l, L = 2, 4
x, m = F(2, 7), F(1, 25)
for values in combinations_with_replacement((0, F(1, 200), F(1, 4), F(1, 2), 1), L+l):
    y = [v+m*m*(1-v) for v in values]
    z = [x*(x+2*m)*(1-v)/d for d, v in zip(y, values)]
    for c in (1, F(4, 3), 8, 10**4):
        inv = F(1, c)
        Y = prod(max(1, c*a) for a in z[:L])
        check("cancellation", prod(y)*Y == prod(
            max(d, c*x*(x+2*m)*(1-v)) if i < L else d
            for i, (d, v) in enumerate(zip(y, values))))
        hit = later = 0
        for j in range(1, l+1):
            check("first", prod(z[:j])*c**j <= Y)
            check("tail", (prod(z[L:L+j])*c**j)**L <= Y**j)
            hit += j*comb(l, j)*inv**j
            later += comb(l, j)*inv**j
        check("derivative", hit == l*inv*(1+inv)**(l-1))
        check("binomial", later == (1+inv)**l-1)

# Exact weighted concavity with Lth powers, including a large rare atom.
for L in range(1, 15):
    for j, a, p in product(range(1, L+1), (1, 2, 37), (F(1, 2), F(1, 10**10))):
        check("concavity", (1-p+p*a**j)**L <= (1-p+p*a**L)**j)

# Exponentiate the integral of the exact step count against dy/y.
for slots in combinations_with_replacement((1, 2, 3, 7, 11), 5):
    for top in (1, 2, 4, 11, 13):
        grid = sorted({t for t in slots if t <= top} | {top})
        step = prod(F(b, a)**sum(t <= a for t in slots)
                    for a, b in zip(grid, grid[1:]))
        check("layer integral", step == prod(max(1, F(top, t)) for t in slots))
for beta_power in range(1, 15):
    N = 32*3**beta_power
    check("thermal width", F(2*N, N//32+1) == F(64*N, N+32))
    check("finite width loss", 0 < 64**4-(F(2*N, N//32+1))**4
          <= F(128*64**4, N))
print(dict(checks))
print("Overlap short product:", sum(checks.values()), "exact checks passed")
