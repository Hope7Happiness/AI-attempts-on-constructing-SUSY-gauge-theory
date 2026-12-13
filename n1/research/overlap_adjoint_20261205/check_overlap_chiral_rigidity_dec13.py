"""Rational projection tests with real entries repeated on paired lines."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def det(rows):
    m = [list(map(F, row)) for row in rows]
    d = F(1)
    for i in range(len(m)):
        j = next((j for j in range(i, len(m)) if m[j][i]), None)
        if j is None:
            return F()
        if j != i:
            m[j], m[i] = m[i], m[j]
            d *= -1
        d *= m[i][i]
        for j in range(i+1, len(m)):
            if m[j][i]:
                q = m[j][i]/m[i][i]
                m[j] = [x-q*y for x, y in zip(m[j], m[i])]
    return d


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def projection(w):
    basis = []
    for col in zip(*w):
        z = list(map(F, col))
        for v in basis:
            q = dot(z, v)/dot(v, v)
            z = [x-q*y for x, y in zip(z, v)]
        basis.append(z)
    return [[sum(v[i]*v[j]/dot(v, v) for v in basis) for j in range(len(w))]
            for i in range(len(w))]


def rotate(w, step):
    m = list(w)
    for i in range(0, 8, 2):
        x, y = step if i % 4 == 0 else step[::-1]
        m[i] = [x*u-y*v for u, v in zip(w[i], w[i+1])]
        m[i+1] = [y*u+x*v for u, v in zip(w[i], w[i+1])]
    return m


def outcomes(w):
    p = {s: det([w[i] for i in s])**2 for s in combinations(range(8), 4)}
    total = sum(p.values())
    return {s: v/total for s, v in p.items()}


def test(k, step, seed):
    chosen = (0, 2, 4, 5) if k == 2 else (2, 3, 4, 5)
    ref = {0, 1, 4, 5}
    rng = Random(seed)
    Y = [[F(i == j) for j in chosen] for i in range(8)]
    base = [[x if i in chosen else F(rng.randint(-3, 3), 10**8) for x in row]
            for i, row in enumerate(Y)]
    eps = F(1, 10**6)
    ymat = projection(Y)
    target = outcomes(rotate(Y, step))
    conditional = None
    for u, v in product((F(1, 4), F(1, 2)), (F(1, 8), F(1, 15))):
        w = [[x*(u if i < 4 else v)**(-1 if i in ref else 1) for x in row]
             for i, row in enumerate(base)]
        p = projection(w)
        q = rotate(w, step)
        law = outcomes(q)
        stats = []
        at = {}
        for s, prob in law.items():
            miss = set(s) ^ ref
            a = len(miss & set(range(4)))
            b = len(miss)-a
            stats.append((a, b, prob))
            if (a, b) == (k, 0):
                at[s] = prob
        mass = sum(at.values())
        check(mass >= 1-eps)
        cond = {s: w/mass for s, w in at.items()}
        if conditional is not None:
            check(cond == conditional)
        conditional = cond
        a, b = [sum(row[i]*row[2] for row in stats) for i in (0, 1)]
        va = sum((i-a)**2*z for i, j, z in stats)
        vb = sum((j-b)**2*z for i, j, z in stats)
        check(va <= 16*eps and vb <= 2*b and b <= 4*eps)
        check(b*b <= eps*(vb+b*b))
        loss = sum((p[i][j]-ymat[i][j])**2 for i, j in product(range(8), repeat=2))
        check(loss <= (32+8+4)*eps)
        cross = sum(p[i][j]**2 for i, j in product(range(2), range(2, 4)))
        parts = sum(p[i][i]-sum(p[i][j]**2 for j in block) for block in
                    (range(2), range(2, 4)) for i in block)
        check(parts+2*cross == va)
        variation = sum(abs(law[s]-target[s]) for s in law)
        check(variation <= (3**4*(8+4*34)+2)*eps)
        rot = projection(q)

        def principal(I):
            return det([[rot[i][j] for j in I] for i in I])

        for h in range(5):
            for I in combinations(range(4), h):
                left = [i for i in I if i < 2]
                right = [i for i in I if i >= 2]
                diff = principal(left)*principal(right)-principal(I)
                check(0 <= diff <= sum(rot[i][j]**2 for i in left for j in right))
                check(principal(I) == sum(v for s, v in law.items() if set(I) <= set(s)))


if __name__ == "__main__":
    for args in product((2, 4), ((F(1), F()), (F(3, 5), F(4, 5))), range(3)):
        test(*args)
    for n in range(1, 9):
        check(sum(2**(n-h) for h in range(n+1)
                  for _ in combinations(range(n), h)) == 3**n)
    print("Overlap chiral rigidity:", count, "exact assertions")
