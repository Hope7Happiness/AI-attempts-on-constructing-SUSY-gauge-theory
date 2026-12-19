"""Exact diagnostics for the charged cluster and the neutral-image comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod
from random import Random

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


def matrix(m, n, entry):
    return [[F(entry(i, j)) for j in range(n)] for i in range(m)]


def determinant(a):
    a = [list(row) for row in a]
    value = F(1)
    for i in range(len(a)):
        j = next((k for k in range(i, len(a)) if a[k][i]), None)
        if j is None:
            return 0
        if j != i:
            a[j], a[i] = a[i], a[j]
            value = -value
        pivot = a[i][i]
        value *= pivot
        for row in a[i+1:]:
            if row[i]:
                t = row[i]/pivot
                for k in range(i+1, len(a)):
                    row[k] -= t*a[i][k]
    return value


def bordered():
    # Real quaternion entries. Complex matrices have two identical copies.
    # A general rank update need not respect the circle, which is not used
    # by the bordered determinant identity.
    rng = Random(305)
    for q, k, N in product(range(4), (1, 2), (96, 288)):
        h, V = 2*k, N**4
        p = 2*q+h
        d = p+3
        for lost in range(q+1):
            for kind in ("unchanged", "singular K", "dense", "zero output"):
                singular = [F(0) if j < lost else F(3, 5) for j in range(q)]
                low = matrix(p, p, lambda i, j: 0)
                for j, s in enumerate(singular):
                    low[j][j] = low[q+j][q+j] = s*s
                    low[j][q+j] = s*F(4, 5)
                    low[q+j][j] = -s*F(4, 5)
                hard = (F(2), F(3), F(5))
                D = matrix(d, d, lambda i, j: low[i][j] if max(i, j) < p else
                           (hard[i-p] if i == j else 0))
                if kind == "dense":
                    E = matrix(d, d, lambda i, j: F(rng.randrange(-3, 4), 7))
                elif kind == "zero output":
                    E = matrix(d, d, lambda i, j: -D[i][j])
                else:
                    E = matrix(d, d, lambda i, j: 0)
                    if kind == "singular K":
                        for j in range(p):
                            E[j][j] = F(1)
                        E[p][p], E[0][p], E[p][0] = -hard[0], F(1), F(-1)
                out = matrix(d, d, lambda i, j: D[i][j]+E[i][j])
                K = matrix(d, d, lambda i, j: int(i == j)
                           + (E[i][j]/hard[i-p] if i >= p else 0))
                M = [list(map(lambda x: V*x, low[i]))+[-N**2*x for x in E[i]]
                     for i in range(p)]
                M += [[N**2*F(i == j) for j in range(p)]+K[i] for i in range(d)]
                direct = determinant(out)
                relative = determinant(M)
                check("border without R", relative*prod(hard) == V**p*direct)
                if kind == "singular K":
                    check("invertible update with singular K", determinant(K) == 0 and direct != 0)
                # Each paired quaternion singular value occurs twice in the
                # single real copy. Determinant of the entire right multiplier.
                right = prod(F(1)/(1+V**2*s*s) for s in singular)
                actual = prod(hard)*F(1, V**h)*prod(s*s+F(1, V**2) for s in singular)
                check("physical Pfaffian power", actual*abs(relative*right) == abs(direct))
                source = matrix(p, p, lambda i, j: int(i == j)+V**2*
                                sum(low[a][i]*low[a][j] for a in range(p)))
                check("right multiplier", right**2*determinant(source) == 1)


def compressed_sign():
    # One incoming protected line coupled to an opposite charge.
    # With gamma=(+1,-1), the original sign diag(-1,-1) has index one.
    # The neutral output uses one negative and one positive sign.
    for t in (F(0), F(1, 200), F(1, 7), F(1, 3)):
        c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        check("sign square", c*c+s*s == 1)
        # gamma=(+1,-1), eps'=(-c,s;s,c). The output is generally
        # invertible even though polar correction on Q gives exact zero.
        D = [[(1-c)/2, s/2], [-s/2, (1-c)/2]]
        check("neutral kernel need not survive", (determinant(D) == 0) == (s == 0))
        check("compression correction", 0 <= 1-c <= s*s and c > 0)
        check("residual", D[0][1]**2+D[1][1]**2 == (1-c)/2)
        check("circle", determinant(D) == D[0][0])
        check("index on complement", (-1-1)//2 == -1)


def limiting_kernel():
    # Full limiting bordered system after eliminating regular marked slots.
    # Include saturated directions R=0 and a deliberately noncommuting
    # projection onto ker U^*. Test the two chiral equations separately.
    rng = Random(270)
    for q in (1, 2, 3):
        for angles in product(((F(0), F(1)), (F(3, 5), F(4, 5)), (F(1), F(0))), repeat=q):
            for k in (1, 2):
                h, m = 2*k, q+2*k
                R = [t[1] for t in angles]
                T = [t[0] for t in angles]
                for mode in ("dense", "zero", "diagonal"):
                    U = matrix(m, h, lambda i, j: rng.randint(-2, 2) if i < q
                               else int(i == j+q))
                    phi = matrix(m, q, lambda i, j: rng.randint(-2, 2) if mode == "dense"
                                 else int(mode == "diagonal" and i == j))
                    a = matrix(m, q, lambda i, j: T[j]*int(i == j)+phi[i][j]*R[j])
                    test = [a[i]+U[i] for i in range(m)]
                    rev = matrix(q, m, lambda i, j: -(T[i]*int(i == j)
                                 + phi[j][i]*(R[j] if j < q else 1)))
                    rev += matrix(h, m, lambda i, j: U[j][i]*(R[j] if j < q else 1))
                    check("one chiral test", abs(determinant(test)) == abs(determinant(rev)))
                    change = matrix(q, q, lambda i, j:
                                    a[i][j]-sum(U[i][r]*a[q+r][j] for r in range(h)))
                    check("annihilator", determinant(change) == determinant(test))
                    check("normalization", all(s*s+t*t == 1 for s, t in angles))


def color():
    # Haar second moments already hold on the 24 proper signed permutations.
    rotations = []
    for perm in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            r = matrix(3, 3, lambda i, j: signs[i]*int(j == perm[i]))
            if determinant(r) == 1:
                rotations.append(r)
    check("rotation count", len(rotations) == 24)
    for i, j, m, n in product(range(3), repeat=4):
        check("real color contraction", sum(r[i][j]*r[m][n] for r in rotations)
              == 8*int(i == m and j == n))
    rng = Random(651)
    for _ in range(64):
        u, v = (matrix(3, 4, lambda i, j: rng.randint(-5, 5)) for _ in range(2))
        def length2(y):
            return sum(t*t for row in y for t in row)
        def inner2(r):
            w = matrix(3, 4, lambda i, j: sum(r[i][s]*v[s][j] for s in range(3)))
            z = [F(0)]*4
            for (a, b, c, d), (e, f, g, h) in zip(u, w):
                z[0] += a*e+b*f+c*g+d*h
                z[1] += a*f-b*e-c*h+d*g
                z[2] += a*g+b*h-c*e-d*f
                z[3] += a*h-b*g+c*f-d*e
            return sum(x*x for x in z)
        squared = [inner2(r) for r in rotations]
        check("quaternionic normals", sum(squared) == 8*length2(u)*length2(v))
        check("finite list", 3*max(squared) >= length2(u)*length2(v))


def powers():
    for k, q, d, N in product((1, 2, 4), range(4), (0, 1, 7), (96, 288, 864)):
        V, h = N**4, 2*k
        check("placement gain", F(V**d*V**h, V**(k+d)) == N**(4*k))
        for L in (1, 2, 4):
            for l in range(h, h+2*q+1):
                check("terminal powers", F(L**4, N**5)**h*F(L**4, N)**(l-h)*N**(10*k)
                      == L**(8*k)*F(L**4, N)**(l-h))
        for eta in (F(1, 100), F(1, 10), F(1, 4)):
            theta = eta/16
            # 3 A_*/pi^2 = 6-eta
            check("strict gain", (4+6-eta)*k+(-5+4*theta)*h == -eta*k/2)


if __name__ == "__main__":
    bordered()
    compressed_sign()
    limiting_kernel()
    color()
    powers()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
