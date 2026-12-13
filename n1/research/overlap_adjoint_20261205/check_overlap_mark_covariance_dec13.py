"""Exact occupied-line tests for the full terminal mark response."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def transpose(a):
    return list(zip(*a))


def reduce_matrix(a):
    n = len(a)
    x = [list(map(F, row))+[F(i == j) for j in range(n)] for i, row in enumerate(a)]
    det = F(1)
    for i in range(n):
        k = next((k for k in range(i, n) if x[k][i]), None)
        if k is None:
            return 0, None
        if i != k:
            x[i], x[k] = x[k], x[i]
            det = -det
        pivot = x[i][i]
        x[i] = [v/pivot for v in x[i]]
        det *= pivot
        for j in range(n):
            if i == j:
                continue
            f = x[j][i]
            x[j] = [u-f*v for u, v in zip(x[j], x[i])]
    return det, [row[n:] for row in x]


def occupation():
    # Real columns with a spectator doublet give genuine quaternionic lines.
    rng = Random(12296)
    for n in (2, 3, 4):
        rows = range(2*n)
        for _ in range(7):
            w = [[rng.randint(-4, 4) for j in range(n)] for i in rows]
            grams = {s: reduce_matrix([w[i] for i in s])[0]**2
                     for s in combinations(rows, n)}
            norm = sum(grams.values())
            check(norm == reduce_matrix(multiply(transpose(w), w))[0] > 0)
            for cut in range(1, n):
                for t, u in product((F(1, 2), F(1), F(2, 3)), repeat=2):
                    m = [t*t if i < 2*cut else u*u for i in rows]
                    e = [-1 if i % 2 == 0 else 1 for i in rows]
                    z = [[v*(t if i < 2*cut else u)**e[i] for v in w[i]]
                         for i in rows]
                    gram, inverse = reduce_matrix(multiply(transpose(z), z))
                    projection = multiply(multiply(z, inverse), transpose(z))
                    check(multiply(projection, projection) == projection)
                    check(sum(projection[i][i] for i in rows) == n)
                    outcomes = []
                    for chosen, weight in grams.items():
                        miss = [int((i in chosen) != (e[i] < 0)) for i in rows]
                        a, b = sum(miss[:2*cut]), sum(miss[2*cut:])
                        check((a+b) % 2 == 0)
                        mass = weight*t**(2*a)*u**(2*b)
                        outcomes.append((mass, a, b))
                        check(mass == prod(m[::2]) *
                              reduce_matrix([z[i] for i in chosen])[0]**2)
                    total = sum(x for x, a, b in outcomes)
                    check(total == prod(m[::2])*gram)

                    def expect(p, q):
                        return sum(x*a**p*b**q for x, a, b in outcomes)/total

                    ma, mb = expect(1, 0), expect(0, 1)
                    va, vb = expect(2, 0)-ma**2, expect(0, 2)-mb**2
                    cov = expect(1, 1)-ma*mb
                    wa, wb, cross = F(0), F(0), F(0)
                    for i, j in combinations(rows, 2):
                        weight = projection[i][j]**2
                        ai, aj = e[i]*(i < 2*cut), e[j]*(j < 2*cut)
                        bi, bj = e[i]-ai, e[j]-aj
                        wa += weight*(ai-aj)**2
                        wb += weight*(bi-bj)**2
                        cross += weight*(ai-aj)*(bi-bj)
                    check((wa, wb, cross) == (va, vb, cov))
                    check(abs(cov) <= min(va, vb))
                    check(va <= 2*ma and vb <= 2*mb)


def mixtures():
    for k in range(2, 26):
        for p in (F(0), F(1, 32), F(1, 6)):
            mass = (1-p)/2
            a, b = 2*mass, 2*k*mass
            va, cov = 4*mass-a*a, -a*b
            check(-cov > va)
            check(va == 1-p*p and cov == -(1-p)**2*k)
    rng = Random(735)
    for _ in range(150):
        # The fixed-rank test includes massless terms and saturated terms.
        h = {(a, b): rng.randint(1, 40) for a in range(5) for b in range(7)
             if (a+b) % 2 == 0}
        x = F(2, 1+3**rng.randint(1, 6))

        def moment(s, t, i, j):
            return sum(c*x**(a+b)*s**a*t**b*a**i*b**j for (a, b), c in h.items())

        def total(s, t):
            return moment(s, t, 0, 0)

        zero = total(F(0), F(0))
        top = total(F(1), F(0))
        all_marks = total(F(1), F(1))
        check(top/zero == (top/all_marks)/(zero/all_marks))
        for s, t in [(F(1), F(1, 2)), (F(1, 2), F(1, 2)), (F(1, 3), F(1, 6))]:
            z = total(s, t)
            a, b = moment(s, t, 1, 0)/z, moment(s, t, 0, 1)/z
            cross = moment(s, t, 1, 1)/z-a*b
            va = moment(s, t, 2, 0)/z-a*a
            g = sum(c*x**(i+j)*s**i*t**j*i*(i+j) for (i, j), c in h.items())
            check(va+cross == g/z-a*(a+b))
            check(va <= 4*a)
            check(t*sum(c*x**(i+j)*s**i*j*t**(j-1)
                        for (i, j), c in h.items() if j)/z == b)
            check(s*t*sum(c*x**(i+j)*i*j*s**(i-1)*t**(j-1)
                          for (i, j), c in h.items() if i*j)/z-a*b == cross)


if __name__ == "__main__":
    occupation()
    mixtures()
    print("Overlap mark covariance:", count, "exact assertions")
