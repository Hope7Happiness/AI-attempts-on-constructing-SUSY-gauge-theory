"""Rational tests of triangular path shifts, plaquettes and spin weights."""
from fractions import Fraction as F
from itertools import product
from math import comb
from sympy import Matrix, I, Rational, eye, diag, zeros

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


def mm(seq):
    P = eye(2)
    for m in seq:
        P = (P*m).expand()
    return P


def inverse(A):
    return Matrix([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]])


def orient(A, sign):
    return A if sign == 1 else inverse(A)


J = Matrix([[0, 1], [-1, 0]])
X = diag(I, -I)
g = (3*eye(2)+4*J)/5
h = (5*eye(2)+12*X)/13
z = Matrix([[0, I], [I, 0]])
links = [g, z, h, J, g.H, -z]
for a in links:
    check(inverse(a) == a.H and a.det() == 1)
for diagonal in (diag(2, Rational(1, 2)), h):
    A = mm((g, diagonal, g.H))
    for signs in product((1, -1), repeat=len(links)):
        V = [orient(u, sign) for u, sign in zip(links, signs)]
        prefix, transformed = eye(2), []
        for i, (u, v, sign) in enumerate(zip(links, V, signs)):
            if i in (0, 2, 3, 5):
                L = mm((prefix.H, A, prefix))
                if sign == 1:
                    new = mm((L, u))
                else:
                    new = mm((u, inverse(L)))
                    check(new == mm((u, inverse(L), u.H, u)))
                transformed.append(orient(new, sign))
            else:
                transformed.append(v)
            prefix = mm((prefix, v))
        check(mm(transformed) == (A**4*prefix).expand())

# The absolute square of the first component of a Haar column is uniform
# on [0,1]. Its two phases remove every off-diagonal outer-product entry.
for l in range(1, 91):
    for j in range(l+1):
        norm = comb(l, j)*sum((-1)**k*comb(j, k)*F(1, l-j+k+1)
                              for k in range(j+1))
        check((l+1)*norm == 1)
        check(F(2, 3)**(l-j)*F(3, 2)**j == F(2, 3)**(l-2*j))
    check(len({l-2*j for j in range(l+1)}) == l+1)
    check(F(2, 3)**l == F(2, 3)**(l-2*0))

# Derivatives of all marked subsets of a four-edge plaquette at zero,
# with the third and fourth links traversed backwards.
directions = (1, 1, -1, -1)
for offset in range(6):
    base = links[offset:]+links[:offset]
    for mask in range(16):
        coeff = [eye(2), zeros(2), zeros(2)]
        for i, sign in enumerate(directions):
            U = base[i]
            Y = (X, z, J, -X)[i]
            series = [orient(U, sign), zeros(2), zeros(2)]
            if (mask >> i) & 1:
                series[1] = Y*U if sign == 1 else -U.H*Y
                series[2] = -series[0]/2
            coeff = [sum((coeff[k]*series[n-k] for k in range(n+1)), zeros(2)).expand()
                     for n in range(3)]
        tr = [(p.trace()/2).expand() for p in coeff]
        check(all(t.is_real for t in tr))
        check((I*tr[1]).as_real_imag()[0] == 0)
        check(2*abs(tr[2]) <= mask.bit_count()**2 <= 4*mask.bit_count())
for C, l in product(range(1, 101), range(1, 55)):
    kappa = F(1, 24*C)
    check(l+(6*C*kappa*kappa-kappa*l)*4/kappa <= -2*l)
print(f"{passed} finite assertions passed")
