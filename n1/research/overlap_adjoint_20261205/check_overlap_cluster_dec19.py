"""Finite exact algebra for the fixed low cluster. Python 3, standard library."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


def gaussian_mul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def full_minors(columns):
    # Exterior multiplication by a new first column at each step.
    minors = {(): (1, 0)}
    for col in reversed(columns):
        updated = {}
        size = len(next(iter(minors)))+1
        for rows in combinations(range(len(col)), size):
            a = b = 0
            for j, index in enumerate(rows):
                x, y = gaussian_mul(col[index], minors[rows[:j]+rows[j+1:]])
                a += (-1)**j*x
                b += (-1)**j*y
            updated[rows] = (a, b)
        minors = updated
    return minors


def mix_rows(rows):
    m = [list(row) for row in rows]
    for i in range(1, len(m)):
        # Real orthogonal changes of the quaternionic frame.
        a, b = m[0], m[i]
        m[0] = [F(3*x+4*y, 5) for x, y in zip(a, b)]
        m[i] = [F(3*y-4*x, 5) for x, y in zip(a, b)]
    return m


def matrix(s, h):
    # Arbitrary left and right orthonormal frames on a diagonal rectangular
    # matrix, followed by unit quaternion multiplication on the left.
    q = len(s)
    r = mix_rows([[s[j]*(i == j) for j in range(q)] for i in range(q+h)])
    r = list(zip(*mix_rows(zip(*r))))
    c = []
    for i, row in enumerate(r):
        a, b, u, v = (F((-1)**(i+j+(i*j) % 3), 2) for j in range(4))
        c.append([z for x in row for z in [(x*a, x*b), (x*u, x*v)]])
        c.append([z for x in row for z in [(-x*u, x*v), (x*a, -x*b)]])
    return list(zip(*c))


def gram(cols):
    out = []
    for x in cols:
        row = []
        for y in cols:
            pairs = [gaussian_mul((a, -b), z) for (a, b), z in zip(x, y)]
            row.append(tuple(map(sum, zip(*pairs))))
        out.append(row)
    return out


def rectangular():
    # Entries are in V times the original Cayley block. Each (s,r)
    # satisfies r^2(1+s^2)=1. Include exact losses of every rank.
    heights = ((0, F(1)), (F(3, 4), F(4, 5)), (F(5, 12), F(12, 13)),
               (F(9999, 200), F(200, 10001)))
    for q, h in product((1, 2, 3), (0, 2)):
        for j in range(q+1):
            s = [F(0) if i < j else F(i % 2+1, 3) for i in range(q)]
            cols = matrix(s, h)
            minors = full_minors(cols)
            square = sum(x*x+y*y for x, y in minors.values())
            key = tuple(range(2*q))
            check("complex Cauchy-Binet", full_minors(gram(cols))[key] == (square, 0))
            check("repeated singular values", square == prod(s)**4)
            check("full rank", any(z != (0, 0) for z in minors.values()) == (j == 0))
            check("number of minors", len(minors) == comb(2*q+2*h, 2*q))
            for baseline in combinations_with_replacement(heights, q):
                for s0, r in baseline:
                    check("right isometry", (s0*r)**2+r*r == 1)
                scaled = [[(x*baseline[i//2][1], y*baseline[i//2][1]) for x, y in col]
                          for i, col in enumerate(cols)]
                ratio = prod(z*z/(1+s0*s0) for z, (s0, _) in zip(s, baseline))
                check("right determinant", full_minors(gram(scaled))[key] == (ratio**2, 0))
        # Mixed-only increments on initially null directions. Each
        # scalar quaternion contributes two complex diagonal entries.
        for loss in range(1, q+1):
            for x, y in product((-2, -1, 0, 1, 2), repeat=2):
                d = [x*y]*loss+[1]*(q-loss)
                c = matrix(d, h)
                key = tuple(range(2*q))
                check("stationary mixed opening",
                      full_minors(gram(c))[key] == ((x*y)**(4*loss), 0))


def skew_minors(slots):
    d = 2*len(slots)
    skew = [[F(0) for _ in range(d)] for _ in range(d)]
    for i, s in enumerate(slots):
        skew[2*i][2*i+1] = s
        skew[2*i+1][2*i] = -s
    m = list(zip(*mix_rows(zip(*mix_rows(skew)))))

    @lru_cache(None)
    def pf(rows):
        if not rows:
            return 1
        return sum((-1)**(j+1)*m[rows[0]][rows[j]]*pf(rows[1:j]+rows[j+1:])
                   for j in range(1, len(rows)))

    for k in range(len(slots)+1):
        bound = prod(sorted(slots)[k:])
        # Every principal complementary minor, including at true zeros,
        # in small dimensions. Use a fixed spread of sizes in dimension 16.
        size = d-2*k
        selected = combinations(range(d), size)
        if d > 10:
            selected = {tuple(sorted((i+j) % d for j in range(size))) for i in range(d)}
        for rows in selected:
            check("rotated Pfaffian", abs(pf(rows)) <= bound)
        if k == 0:
            check("oriented top", pf(tuple(range(d))) == prod(slots))


def newton_and_saturation():
    for n, q, h in product((96, 288, 864, 2592), range(4), (0, 2)):
        V = n**4
        b = n//32
        for s in combinations_with_replacement((F(0), F(1, 2*V), F(1, V), F(1, 4*n)), q):
            if n == 96 and (q < 3 or len(set(s)) == 1):
                skew_minors([F(0)]*h+[z for z in s for _ in range(2)])
            spectrum2 = [F(0)]*(2*h)+[(2*n*z)**2 for z in s for _ in range(4)]
            powers = [q]+[sum(z**k for z in spectrum2)/4 for k in range(1, q+1)]
            elementary = [F(1)]
            for j in range(1, q+1):
                e = sum((-1)**(i+1)*elementary[j-i]*powers[i] for i in range(1, j+1))
                elementary.append(e/j)
            lift = prod(z*z+F(1, V**2) for z in s)
            B = sum(e*F(2*n, V)**(2*(q-j)) for j, e in enumerate(elementary))
            check("Newton polynomial", B == lift*(2*n)**(2*q))
            check("hard weight", B >= F(2*n, V)**(2*q))
            pairs = [F(0)]*h+[z for z in s for _ in range(2)]
            for k in range(2*q+h+1):
                for omitted in combinations(range(len(pairs)), k):
                    coeff = prod(x for i, x in enumerate(pairs) if i not in omitted)
                    if k < h:
                        check("insufficient saturation", coeff == 0)
                    else:
                        check("complementary product", coeff <= V**(k-h)*lift)
                if k >= h:
                    for L in (1, 2, 7):
                        check("contact power", F(L**4, V*b)**k*V**(k-h) ==
                              32**k*F(L**4, n**5)**h*F(L**4, n)**(k-h))
            check("unmarked vacuum", prod(pairs) == (0 if h else prod(s)**2))


def tuple_counts():
    # Exact ordered tuples on a periodic one-dimensional test set.
    # Forbid distance <=1 and signed hard transitions y-x=2.
    for V in (5, 7, 9, 13):
        for d in (1, 2, 3, 4):
            allowed = [[x for x in range(V) if (2*x+j) % 3] for j in range(d)]
            total = prod(map(len, allowed))
            bad = {(x, y) for x, y in product(range(V), repeat=2)
                   if (y-x) % V in (0, 1, 2, V-1)}
            failed = sum(any(i != j and (t[i], t[j]) in bad
                             for i, j in product(range(d), repeat=2))
                         for t in product(*allowed))
            check("ordered removals", failed <= d*(d-1)*len(bad)*V**max(d-2, 0))
            check("eligible tuples", total-failed >= min(map(len, allowed))**d-failed)


if __name__ == "__main__":
    rectangular()
    newton_and_saturation()
    tuple_counts()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
