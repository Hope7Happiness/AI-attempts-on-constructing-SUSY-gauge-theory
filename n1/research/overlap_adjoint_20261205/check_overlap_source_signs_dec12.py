"""Exact sign and Pfaffian checks, using the positive overlap exponent."""
from functools import cache
from itertools import product
from math import comb, prod
from fractions import Fraction
from sympy import Matrix, I, Rational, eye, zeros, diag, kronecker_product as kron

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


def pf(matrix):
    @cache
    def minor(ix):
        if not ix:
            return 1
        return sum((-1)**(j+1)*matrix[ix[0], ix[j]]*minor(ix[1:j]+ix[j+1:])
                   for j in range(1, len(ix)) if matrix[ix[0], ix[j]] != 0)

    return minor(tuple(range(matrix.rows))).expand() if matrix.rows else 1


J = Matrix([[0, 1], [-1, 0]])
spin = kron(eye(2), J, eye(2))
chir = kron(diag(1, -1), eye(4))
C = -spin*chir
skew = kron(Matrix([[0, 1], [1, 0]]), eye(2), J)
check(pf(C) == 1 and spin.det() == 1)


def theta(v):
    return -v.conjugate()*spin


def wedge(v, w):
    return (v.T*w-w.T*v).expand()


def pair(v):
    return wedge(v, theta(v))


phases = (1, I, -1, -I)
e = [eye(8)[j, :] for j in range(8)]
h = [(3*e[j]+4*I*e[(j+1) % 8])/5 for j in range(8)]
for a, b in product(h+e, repeat=2):
    check(theta(theta(a)) == -a)
    check(pair(a).conjugate() == spin.T*pair(a)*spin)
    check((sum((w*pair(a-w*theta(b)) for w in phases), zeros(8))/4).expand() == wedge(a, b))

# Skew real and non-real orderings, a kernel at zero, and a nontrivial
# conjugate pair on the overlap circle.
for D in ((eye(8)+skew)/2, diag(0, 0, 0, 0, 1, 1, 1, 1), eye(8)):
    check(D.H*D == (D+D.H)/2)
    check(chir*D*chir == D.H)
    check(D.T*C == C*D)
    check(D*spin == spin*D.conjugate())
    for mass in (Rational(1, 96), Rational(1, 3), 1):
        A = C*(mass*eye(8)+(1-mass)*D)
        base = pf(A)
        check(base > 0 and A.T == -A)
        check(A.H*A == mass**2*eye(8)+(1-mass**2)*D.H*D)
        # The last pair overlaps the first one, including a repeated row.
        rows = [h[0], h[2], h[4], h[7], h[0], h[1]]
        t = Rational(1, 16*len(rows))
        W = -A.inv()
        for zeta in ((1, I, -1), (-I, 1, I)):
            vs = [rows[2*j]-zeta[j]*theta(rows[2*j+1]) for j in range(3)]
            B = [pair(v) for v in vs]
            prob = {}
            for eps in product((-1, 1), repeat=3):
                mat = (A+mass*t*sum((s*b for s, b in zip(eps, B)), zeros(8))).expand()
                val = pf(mat)
                check(val.is_real and val > 0)
                check(mat.T == -mat)
                prob[eps] = val/(8*base)
            check(sum(prob.values()) == 1)
            for k in range(1, 8):
                selected = [j for j in range(3) if (k >> j) & 1]
                M = Matrix.vstack(*(row for j in selected for row in (vs[j], theta(vs[j]))))
                reading = (mass*t)**len(selected)*pf((M*W*M.T).expand())
                check(sum(w*prod(eps[j] for j in selected) for eps, w in prob.items()) == reading)

        exact = mass**2*pf((Matrix.vstack(*rows[:4])*W*Matrix.vstack(*rows[:4]).T).expand())
        total = 0
        for a, b in product(phases, repeat=2):
            u, v = rows[0]-a*theta(rows[1]), rows[2]-b*theta(rows[3])
            M = Matrix.vstack(u, theta(u), v, theta(v))
            reading = mass**2*pf((M*W*M.T).expand())
            check(reading.is_real)
            total += a*b*reading/16
        check(total.expand() == exact)


# On the sign cube, the sum of the low-order basis coefficients is
# bounded by the count of subsets times the independent-sign mean.
for p in range(2, 65):
    for k in range(1, p//2+1):
        low = sum(comb(p, j) for j in range(k))
        check(low*Fraction(k, p)**k <= (1+Fraction(k, p))**p)
        check((1+Fraction(k, p))**p <= 3**k)
for p in range(2, 8):
    xs = list(product((-1, 1), repeat=p))
    f = {x: (sum((j+2)*s for j, s in enumerate(x)) % 13) for x in xs}
    parity = lambda x, k: prod(s for j, s in enumerate(x) if (k >> j) & 1)
    vals = [sum(f[x]*parity(x, k) for x in xs) for k in range(2**p)]
    for v in vals:
        check(abs(v) <= vals[0])
    for x in xs:
        check(sum(v*parity(x, k) for k, v in enumerate(vals)) == 2**p*f[x])
print(f"{passed} finite assertions passed")
