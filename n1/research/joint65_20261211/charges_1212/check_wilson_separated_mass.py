"""Exact finite checks. No sampling of the physical gauge integral."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import sympy as S

count = 0


def check(x):
    global count
    if not x:
        raise AssertionError(count)
    count += 1


sx = S.Matrix([[0, 1], [1, 0]])
sy = S.Matrix([[0, -S.I], [S.I, 0]])
sz = S.diag(1, -1)
g = [S.kronecker_product(sx, u) for u in (sx, sy, sz)]
g += [S.kronecker_product(sy, S.eye(2))]
C = g[0] * g[2]
check(C.T == -C)
for u in g:
    check(u.T * C == -C * u)
    for v in g:
        check(u*v + v*u == 2*int(u == v)*S.eye(4))

steps = list(range(1, 5)) + list(range(-4, 0))
P = {j: (S.eye(4) - S.sign(j)*g[abs(j)-1])/2 for j in steps}
squares = set()
for n in (2, 4):
    for word in product(steps, repeat=n):
        if any(word.count(j) != word.count(-j) for j in range(1, 5)):
            continue
        H = S.eye(4)
        for j in word:
            H *= P[j]
        if any(word[i-1] == -word[i] for i in range(n)):
            check(S.expand(H.trace()) == 0)
        else:
            check(S.expand(H.trace()) == -S.Rational(1, 2))
            squares.add(tuple(sorted(word[:2])))
check(len(squares) == 24)

# All 48 coordinates on an isolated oriented plaquette, no spin/color projection.
# Evaluate the original skew form by exact Pfaffian elimination with row pivoting.
def pf(A):
    A = S.MutableSparseMatrix(A)
    out = 1
    for i in range(0, A.rows, 2):
        j = next((j for j in range(i + 1, A.rows) if A[i, j]), None)
        if j is None:
            return 0
        if j != i+1:
            A.row_swap(i+1, j)
            A.col_swap(i+1, j)
            out = -out
        p = A[i, i+1]
        out *= p
        live = [j for j in range(i+2, A.rows) if A[i, j] or A[i+1, j]]
        for k, j in enumerate(live):
            for l in live[k+1:]:
                A[j, l] -= (A[i, j]*A[i+1, l]-A[i, l]*A[i+1, j])/p
                A[l, j] = -A[j, l]
    return out


charge = S.kronecker_product(S.eye(4), C, S.eye(3))
orient = pf(charge)
check(orient**2 == 1)
z = S.Symbol('z')
records = []
for R in (S.eye(3), S.diag(-1, -1, 1)):
    H = S.zeros(48)
    for i, direction in enumerate([1, 3, -1, -3]):
        j = (i+1) % 4
        a, b = slice(12*i, 12*i+12), slice(12*j, 12*j+12)
        L = R if i == 3 else S.eye(3)
        H[a, b] = S.kronecker_product(P[direction], L)
        H[b, a] = S.kronecker_product(P[-direction], L.T)
    check((charge*H).T == -charge*H)
    check((H**4)[:12, :12].trace() == -R.trace())
    # Newton coefficients from the half trace with a separate Pfaffian replay.
    coeff = [S.Integer(1)]
    Hk = S.eye(48)
    powers = []
    for k in range(1, 25):
        Hk = Hk * H
        powers.append(Hk.trace()/2)
        coeff.append(-sum(powers[i-1]*coeff[k-i] for i in range(1, k+1))/k)
    poly = S.Poly.from_list(coeff, z)
    for t in [0, 2, 4, 5]:
        A = -charge*(t*S.eye(48)-H)
        value = pf(A)/orient
        check(value == poly.eval(t))
        check(value**2 == A.det(method='domain-ge'))
    records.append((poly, R.trace()))
(p, a), (q, b) = records
# Positive weights 2 and 3. The derivative here sums all four sites.
Z = 2*p + 3*q
ZA = 2*a*p + 3*b*q
mixed = ZA.diff()*Z - ZA*Z.diff()
check(mixed.degree() == 2*24-5)
check(mixed.LC() == -2*2*3*(a-b)**2)
check((Z.diff()*Z-Z*Z.diff()).is_zero)

# Transfer with noncommuting multiplication and convolution, electric marks on both sides.
M = S.diag(2, 3)
K = S.Matrix([[4, 1], [1, 4]])
X = S.diag(3, -1)
T = M*K*M
for x, y in product(range(-2, 3), repeat=2):
    E = M*S.Matrix([[x, y], [y, x]])*M
    J = T*X*T + E*T + T*E
    c = (J*T**10).trace()/(T**12).trace()
    A = J-c*T**2
    check(A == A.T and A != S.zeros(2))
    for d in range(3, 10):
        check((A*T**(d-2)*A*T**(10-d)).trace() > 0)

# Detect the role of strict injectivity.
K = S.ones(2)
T = M*K*M
J = T*X*T
check(J == (J.trace()/(T**2).trace())*T**2)
for d in range(1, 23):
    u, h = F(-1, 2592), F(1, 2592*d)
    for k in range(d+1):
        check(sum((-1)**(d-j)*comb(d, j)*(u+j*h)**k for j in range(d+1))
              == (factorial(d)*h**d if k == d else 0))
print(count, "exact checks passed")
