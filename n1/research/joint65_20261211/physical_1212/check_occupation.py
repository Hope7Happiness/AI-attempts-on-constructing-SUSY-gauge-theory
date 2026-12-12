"""Exact positive finite-rank mass and occupation tests. No sampled gauge links.

Use python3 -I -B check_occupation.py. Every reduced real coordinate carries
one two-dimensional symplectic doublet. The charged kernels have index ±4.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from random import Random
import sympy as s

counts = Counter()
z = s.Symbol("z")
t = s.Symbol("t")
eps = s.Matrix([[0, 1], [-1, 0]])
rat = s.Rational


def check(tag, truth):
    if not truth:
        raise AssertionError(tag)
    counts[tag] += 1


def pf(A):
    """Independent exact recursion in the original ordered Grassmann basis."""
    assert A == -A.T
    rows = A.tolist()

    @lru_cache(None)
    def p(indices):
        if not indices:
            return 1
        first, rest = indices[0], indices[1:]
        return sum((-1)**j*rows[first][j2]*p(rest[:j]+rest[j+1:])
                   for j, j2 in enumerate(rest) if rows[first][j2])
    return p(tuple(range(A.rows)))


def frame(p, n, seed):
    if seed is None:
        return s.eye(n)[:p, :]
    rng = Random(seed)
    v = s.Matrix([rng.choice([1, 2, -1, -2]) for _ in range(n)])
    return (s.eye(n)-2*v*v.T/(v.T*v)[0])[:p, :]


def example(qplus, qminus, grid, p, h, seed):
    # The fine chirality spaces can have different numbers of zero modes.
    n = len(grid)+max(qplus, qminus)
    I = s.eye(2*n)
    gamma = s.diag(s.eye(n), -s.eye(n))
    C = s.kronecker_product(-gamma, eps)
    J = s.zeros(2*n)
    for i, x in enumerate(grid):
        a, b = i+qplus, n+i+qminus
        J[a, b], J[b, a] = x, -x
    zeros = list(range(qplus))+list(range(n, n+qminus))
    E = I[:, zeros]
    D = (I+J).inv()-E*E.T
    check("GW", D.T*D == (D+D.T)/2 and D.T == gamma*D*gamma)
    check("kernel", D*E == s.zeros(2*n, len(zeros)))
    check("pseudoinverse", D*J == (I-D)*(I-E*E.T))
    check("charge", (C*s.kronecker_product(D, s.eye(2))).is_anti_symmetric())
    check("index", (2*(qplus-qminus)) % 4 == 0)
    Q = s.diag(frame(p, n, seed), frame(p, n, None if seed is None else seed+1))
    trial = s.eye(2*p)
    check("coisometry", Q*Q.T == trial)
    Pi = s.diag(*[int(bool(d <= h*h)) for d in (D.T*D).diagonal()])
    Y = Q*Pi
    check("contraction", (trial-Y*Y.T) == Q*(I-Pi)*Q.T)
    check("chirality", Y*gamma == s.diag(s.eye(p), -s.eye(p))*Y)
    Y0 = Y*E
    l = Y0.cols
    injective = Y0.rank() == l
    prime = s.prod(1/(1+x*x) for x in grid)
    check("prime", prime == (D+E*E.T).det())
    if injective:
        gram = Y0.T*Y0
        P = trial-Y0*gram.inv()*Y0.T if l else trial
        check("projection", P*P == P == P.T and (P*Y0).is_zero_matrix)
        H = P*Y*J*Y.T*P
        check("off block", H == -H.T and H[:p, :p].is_zero_matrix
              and H[p:, p:].is_zero_matrix)
        block = H[:p, p:]
        singular = block*block.T
        # Each singular value once per quartet, including possible zero padding.
        full = s.kronecker_product(H, s.eye(2))
        check("quartets", (full.T*full).charpoly().as_expr()
              == s.expand(singular.charpoly().as_expr()**4))
        predicted = s.Poly(s.expand(t**l*prime*gram.det()*
                                     (s.eye(p)+t*t*singular).det()), t)
        if l and not (Y0.T*Y*(I-E*E.T)).is_zero_matrix:
            check("nonorthogonal", not (Y0.T*Y*(I-E*E.T)).is_zero_matrix)
            if P*Y*J*Y.T*P != Y*J*Y.T:
                naive = Y*J*Y.T
                check("essential compression", (trial+naive).det() != (trial+H).det())
    else:
        predicted = s.Poly(0, t)
        check("missed kernel", (Y0.T*Y0).det() == 0)
    # Separate determinant calculation of all coefficients. The spin
    # doublet makes the positive square root a single real determinant.
    raw = s.Poly((D+(I-D)*Y.T*Y*t).det(method="domain-ge"), t)
    check("polynomial", raw == predicted)
    check("rank cap", raw.is_zero or raw.degree() <= Y.rank())
    check("positive even", all(k[0] % 2 == 0 and a >= 0 for k, a in raw.terms()))
    for u in (rat(3, 4), rat(5, 9), rat(7, 16), rat(1, 5)):
        mass = u*Y.T*Y
        A = I-mass
        # Pull A^(1/2) out by congruence on the Grassmann variables.
        # A is the single-copy positive matrix, so its determinant is
        # exactly the determinant of the doubled square root.
        inside = D+mass*A.inv()
        val = A.det()*pf(C*s.kronecker_product(inside, s.eye(2)))/pf(C)
        check("oriented Pfaffian", val == raw.eval(u))
        if Pi == I and u != rat(1, 5):
            # For a full-band projection these three masses give rational
            # square roots, permitting a literal direct D_M computation.
            root = I+(s.sqrt(1-u)-1)*Y.T*Y
            check("square root", root*root == A)
            direct = C*s.kronecker_product(mass+root*D*root, s.eye(2))
            check("direct orientation", pf(direct)/pf(C) == val)
        if val:
            mean = u*raw.diff().eval(u)/(2*val)
            exact = rat(l, 2)+(u*u*singular*(s.eye(p)+u*u*singular).inv()).trace()
            check("mean", mean == exact and 0 <= mean <= rat(Y.rank(), 2))
            check("zero modes count", mean >= rat(l, 2))
    for nu in (rat(1, 2), rat(1, 5)):
        # Deletion identity on different ordered chiral flags. Each real
        # reduced row is a rank-two quaternionic pair in the full space.
        order = list(range(2*p))
        for mode in (0, 1):
            if mode:
                Random(3231+qplus+7*qminus).shuffle(order)
            update = s.zeros(2*n)
            old = D.det()
            for j, index in enumerate(order):
                y = Y[index:index+1, :]
                added = y.T*y
                H = D+(I-D)*(update+nu*added)
                val = H.det(method="domain-ge")
                check("monotone increment", val >= old >= 0)
                midpoint = (D+(I-D)*(update+nu*added/2)).det(method="domain-ge")
                check("affine increment", 2*midpoint == old+val)
                if val:
                    # The doubled trace is two times the reduced trace.
                    ratio = nu*(y*H.inv()*(I-D)*y.T)[0]
                    check("bounded deletion", 0 <= ratio <= 1)
                    if old == 0:
                        check("newly saturated", ratio == 1)
                else:
                    ratio = 0
                    check("null deletion", old == 0)
                check("two-row identity", (1-ratio)*val == old)
                if j == 0:
                    check("first pair", ratio == 0)
                old = val
                update += nu*added
            check("flag endpoint", old == raw.eval(nu))
    return raw


def mixtures(polys):
    for i, j in combinations_with_replacement(range(len(polys)), 2):
        for a, b in ((1, 1), (1, 123), (997, 2)):
            p = a*polys[i]+b*polys[j]
            if not p.eval(0):
                continue
            for u in (rat(1, 8), rat(1, 3), rat(1, 2), rat(9, 10)):
                w = [p.nth(2*k)*u**(2*k) for k in range(p.degree()//2+1)]
                prob = [v/sum(w) for v in w]
                mean = sum(k*v for k, v in enumerate(prob))
                check("mixture mean", mean == u*p.diff().eval(u)/(2*p.eval(u)))
                check("zero atom", prob[0] == p.eval(0)/p.eval(u))
                if mean < 1:
                    check("upper bound", p.eval(u)/p.eval(0) <= 1/(1-mean))
                check("rank lower", mean <= (len(prob)-1)*(1-prob[0]))
    for m, u in product((1, 2, 10, 1000), (rat(1, 7), rat(1, 2), rat(3, 4))):
        # The first polynomial is the sum of a constant and a pure
        # quadratic sector. Its upper bound is attained exactly.
        p = s.Poly(1+m*t*t, t)
        mean = u*p.diff().eval(u)/(2*p.eval(u))
        check("saturation", mean < 1 and p.eval(u) == 1/(1-mean))
        # Positive even mixtures can also keep mean EXACTLY one,
        # while the ratio diverges with m at fixed u.
        q = s.Poly(1+m*t*t+t**4/u**4, t)
        check("sharp threshold", u*q.diff().eval(u) == 2*q.eval(u)
              and q.eval(u)/q.eval(0) == 2+m*u*u)


if __name__ == "__main__":
    polynomials = []
    grid = (s.Integer(3), rat(-4, 3), rat(3, 4))
    for qp, qm, p, seed in [(0, 0, 2, 11), (0, 0, 3, 42), (1, 1, 2, 47),
                            (1, 1, 3, 71), (2, 0, 3, 6), (0, 2, 3, 14),
                            (2, 2, 3, 56), (2, 0, 1, 13), (1, 1, 2, None)]:
        for h in (rat(1), rat(3, 5), rat(1, 2)):
            polynomials.append(example(qp, qm, grid, p, h, seed))
    mixtures(polynomials)
    print(dict(counts))
    print("passed", sum(counts.values()))

