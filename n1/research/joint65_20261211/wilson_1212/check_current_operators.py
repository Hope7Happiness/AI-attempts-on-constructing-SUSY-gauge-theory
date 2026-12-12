"""Exact algebra for the Wilson current proof.

The gauge factor is a three-dimensional differentiation fixture, not a
Wilson gauge integral. All six CAR modes and their complete Fock space
are present. SymPy uses rationals throughout.
"""
from sympy import SparseMatrix as Mat, Rational as Q, eye, zeros

assertions = 0
entries = 0


def equal(left, right):
    global assertions, entries
    assert left == right, "matrix identity %d" % (assertions + 1)
    assertions += 1
    entries += left.rows * left.cols


def comm(a, b):
    return a*b - b*a


def anti(a, b):
    return a*b + b*a


def tensor(a, b):
    return Mat(a.rows*b.rows, a.cols*b.cols, {
        (i*b.rows+k, j*b.cols+l): x*y
        for (i, j), x in a.todok().items()
        for (k, l), y in b.todok().items()
    })


def direct(blocks):
    return Mat.diag(*blocks)


def mode(k):
    return Mat(64, 64, {
        (j ^ (1 << k), j): (-1)**((j % (1 << k)).bit_count())
        for j in range(64) if j & (1 << k)
    })


rows = [mode(j) for j in range(6)]
identity = Mat(eye(64))
zero = Mat(zeros(64))
for i, a in enumerate(rows):
    for j, b in enumerate(rows):
        equal(anti(a, b.T), identity if i == j else zero)
        equal(anti(a, b), zero)

# The triangular assembly has a nontrivial annihilation pair. The
# occupation weight runs over all six-mode subsets, including 0 and 63.
densities = []
inverses = []
for j in range(3):
    quadratic = rows[j]*rows[(j+3) % 6]
    left = identity + Q(j+1, 2)*quadratic
    left_inverse = identity - Q(j+1, 2)*quadratic
    factors = []
    for occupation in range(64):
        f = j+1
        for k in range(6):
            if not (occupation & (1 << k)):
                f *= k+j+2
        factors.append(f)
    middle = Mat.diag(*factors)
    middle_inverse = Mat.diag(*(Q(1, f) for f in factors))
    densities.append(left*middle*left.T)
    inverses.append(left_inverse.T*middle_inverse*left_inverse)

B = direct(densities)
inv = direct(inverses)
equal(B*inv, Mat(eye(192)))
D = tensor(Mat([[0, 1, -1], [-1, 0, 1], [1, -1, 0]]), identity)
W = tensor(Mat([[3, 1, 1], [1, 3, 1], [1, 1, 3]]), identity)
A = W*B*W
equal(D.T, -D)
equal(D*W, W*D)
assert comm(D, B) != Mat(zeros(192))
equal(D.T*A*D, -A*D*D-comm(D, A)*D)
L = inv*comm(D, B)
eqs = []
for k in range(6):
    c = tensor(Mat(eye(3)), rows[k])
    C = inv*c*B
    X = inv*c*anti(D, B)
    adj = inv*X.T*B
    equal(X, 2*C*D+C*L)
    equal(adj, -(2*D+L)*c.T)
    equal(comm(D, C), comm(C, L))
    M = W*c*anti(D, B)*W
    equal(M, W*B*X*W)
    equal(M, 2*c*D*A-c*comm(D, A))
    equal(-M.T, W*anti(D, B)*c.T*W)
    equal(-M.T, 2*A*D*c.T+comm(D, A)*c.T)
    eqs.append((X, adj, 2*C, C*L, -2*c.T, -L*c.T))

# Noncommutation is essential even with the same Lie derivative
# for both weighted factors. Test all ordered pairs of two rows,
# plus a pair that is absent from the first pairing factor.
for i, j in [(0, 0), (0, 3), (3, 0), (3, 3), (2, 5)]:
    X, _, a, b, _, _ = eqs[i]
    _, adj, _, _, p, q = eqs[j]
    E = anti(a, p)
    rhs = (E*D*D + a*comm(D, p)*D + p*comm(D, a)*D
           + anti(a, q)*D + anti(b, p)*D + a*comm(D, q)
           + p*comm(D, b) + anti(b, q))
    equal(anti(X, adj), rhs)
    equal(B*E*D*D, -D.T*B*E*D-B*(L*E+comm(D, E))*D)

# The two inverse half-steps must be retained. The ground row of
# an explicitly positive contraction extracts the separated moments.
half = Mat.diag(1, Q(2, 3), Q(3, 7), Q(1, 5))
transfer = half*half
S = Mat([[0, 2, 0, -3], [1, 0, -2, 0], [-3, 1, 0, 4], [2, 0, -1, 0]])
omega = Mat([1, 0, 0, 0])
M = half*S*half
for d in range(3, 20):
    moment = omega.T*M.T*(transfer**(d-1))*M*omega
    equal(moment, omega.T*S.T*(transfer**d)*S*omega)
    equal(moment, Mat([[sum(S[i, 0]**2 * transfer[i, i]**d
                            for i in range(4))]]))
for eps in [Q(1, 4), Q(1, 10), Q(1, 73)]:
    energy = Mat.diag(1, 2, 4, 8)
    resolvent = (Mat(eye(4))+eps*energy).inv()
    equal(comm(S, resolvent),
          eps*resolvent*comm(energy, S)*resolvent)

# Complete spinor reflection, including all electric and magnetic planes.
from sympy import I
zero2 = Mat(zeros(2))
eps2 = Mat([[0, 1], [-1, 0]])
sigmas = [Mat([[0, 1], [1, 0]]), -I*eps2, Mat.diag(1, -1)]
gammas = [Mat.diag(1, 1, -1, -1)]
for sigma in sigmas:
    gammas.append(Mat.vstack(Mat.hstack(zero2, I*sigma),
                              Mat.hstack(-I*sigma, zero2)))
charge = Mat.vstack(Mat.hstack(zero2, eps2), Mat.hstack(eps2, zero2))
reflection = -charge*gammas[0]
equal(reflection, Mat([[0,0,0,1], [0,0,-1,0], [0,-1,0,0], [1,0,0,0]]))
equal(reflection**2, Mat(eye(4)))
signs = [-1, 1, 1, 1]
for mu in range(4):
    equal(gammas[mu].conjugate()*reflection,
          signs[mu]*reflection*gammas[mu])
    for rho in range(4):
        for sigma in range(rho+1, 4):
            coeff = gammas[rho]*gammas[sigma]*gammas[mu]
            equal(signs[rho]*signs[sigma]*coeff.conjugate()*reflection,
                  signs[mu]*reflection*coeff)
gamma5 = gammas[0]*gammas[1]*gammas[2]*gammas[3]
for sign in [-1, 1]:
    equal((Mat(eye(4))+sign*gamma5).conjugate()*reflection/2,
          reflection*(Mat(eye(4))-sign*gamma5)/2)

print(f"{assertions} exact matrix equalities, {entries} scalar entries")

