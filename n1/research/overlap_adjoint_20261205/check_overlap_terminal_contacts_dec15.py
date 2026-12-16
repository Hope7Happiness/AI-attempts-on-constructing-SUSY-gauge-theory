"""Terminal degree, principal determinant and source checks."""
from collections import Counter
from itertools import combinations, product
from math import prod

import sympy as s

checks = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


def subsets(n):
    return [I for m in range(n+1) for I in combinations(range(n), m)]


def rows(n, k):
    a = s.Matrix([i+k for i in range(1, n+1)])
    return s.eye(n)-2*(a*a.T)/a.dot(a)


def count():
    # Two positive lines per chirality with nonconstant site arguments.
    # Work in the real subalgebra of quaternionic matrices.
    y, z = s.symbols("y z")
    v = (s.Rational(7, 3), s.Rational(19, 2))
    for kp, km in ((0, 0), (1, 1), (2, 0), (0, 2)):
        k = kp+km
        n = k+4
        E = s.diag(rows(kp+2, 0), rows(km+2, 1))
        E = E[:, [*range(kp), *range(kp+2, k+2), kp, kp+1, k+2, k+3]]
        test("paired isometry", E.T*E == s.eye(n))
        soft = s.diag(*([0]*k+[1]*4))
        D = s.diag(*([1]*k+[a*w for a in (y, z) for w in v]))
        for j in range(6):
            values = [((i % (kp+2))+1)**j if j < 5 else int(i % 2 == 0)
                      for i in range(n)]
            A = E.T*s.diag(*values)*E
            # det(P+TAT)=det(P+AT^2) since P,T commute.
            p = s.Poly((soft+A*D).det(method="berkowitz"), y, z)
            terms = Counter()
            for I, J in product(subsets(2), repeat=2):
                slots = [*range(k), *(k+i for i in I), *(k+2+i for i in J)]
                t = prod(v[i] for i in I+J)
                a = A.extract(slots, slots).det()
                test("nonnegative", a >= 0)
                terms[len(I), len(J)] += t*a
                if j == 0:
                    test("unit site", a == 1)
                # Raw product of square roots on the positive quartets.
                u = [1/(1+w**2) for w in v]
                test("saturation", (prod(u)*t)**2 == prod(
                    u[i]**(2-I.count(i)-J.count(i))*(1-u[i])**(I.count(i)+J.count(i))
                    for i in range(2)))
            for a, b in product(range(3), repeat=2):
                test("principal", terms[a, b] == p.nth(a, b))
                if a == b and not j:
                    test("ordinary degree", terms[a, b] == sum(
                        prod(v[i] for i in I) for I in combinations(range(2), a))**2)


def elementary(A, m):
    return sum(A.extract(I, I).det() for I in combinations(range(A.rows), m))


def comparison():
    strict = 0
    for i, j in product(range(4), repeat=2):
        # One compulsory kernel line and three optional lines per chirality.
        A = rows(5, i)[:4, :4]
        B = rows(5, j+1)[:4, :4]
        if i == j == 3:
            A[:, 0] = s.zeros(4, 1)
        for W in (A, B):
            k = W[:, 0]
            c = k.dot(k)
            J = s.eye(4)-k*k.T/c if c else s.eye(4)
            for I in subsets(3):
                block = W[:, [0]+[a+1 for a in I]]
                R = J*W[:, [a+1 for a in I]]
                test("Schur", (block.T*block).det() == c*(R.T*R).det())
        if not A[:, 0].dot(A[:, 0]):
            continue
        def projected(W):
            k = W[:, 0]
            return (s.eye(4)-k*k.T/k.dot(k))*W[:, 1:]*s.diag(1, 2, 3)
        L, R = map(projected, (A, B))
        K = L*R.T
        for m in range(4):
            lhs = elementary(K.T*K, m)
            rhs = elementary(L*L.T, m)*elementary(R*R.T, m)
            test("pole degree", 0 <= lhs <= rhs)
            strict += int(bool(lhs < rhs))
    test("loss", strict > 0)


if __name__ == "__main__":
    c = s.Rational(157, 500)*(s.Rational(293, 1000)+s.Rational(14, 256)+s.Rational(1, 32))
    test("soft", 0 < c < s.Rational(1, 8) and 6*c < 1)
    count()
    comparison()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
