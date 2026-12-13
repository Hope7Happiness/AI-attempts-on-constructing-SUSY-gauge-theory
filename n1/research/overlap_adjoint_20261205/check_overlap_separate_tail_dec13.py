"""Exact checks of the parity bound before the signed cross sum."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def det(matrix):
    m = [list(map(F, row)) for row in matrix]
    out = F(1)
    for i, row in enumerate(m):
        if not row[i]:
            j = next((k for k in range(i+1, len(m)) if m[k][i]), None)
            if j is None:
                return F()
            m[i], m[j] = m[j], m[i]
            row = m[i]
            out *= -1
        out *= row[i]
        for j in range(i+1, len(m)):
            if m[j][i]:
                fac = m[j][i]/row[i]
                m[j] = [x-fac*y for x, y in zip(m[j], row)]
    return out


def v(x):
    return sum(row[i]-sum(a*a for a in row) for i, row in enumerate(x))


def parity(x):
    return (-1)**(len(x)//2)*det([[int(i == j)-2*z for j, z in enumerate(row)]
                                  for i, row in enumerate(x)])


def occupation(n, seed):
    # Real projectors with each entry repeated on a quaternionic line.
    size = 2*n
    rows = range(size)
    p = [[F(int(i == j and i < n)) for j in rows] for i in rows]
    if seed == -1:
        p = [[F(int(i % n == j % n), 2) for j in rows] for i in rows]
    elif seed:
        rng = Random(seed)
        for _ in range(4*n):
            i, j = rng.sample(rows, 2)
            for k in rows:
                a, b = p[i][k], p[j][k]
                p[i][k], p[j][k] = (3*a+4*b)/5, (3*b-4*a)/5
            for k in rows:
                a, b = p[k][i], p[k][j]
                p[k][i], p[k][j] = (3*a+4*b)/5, (3*b-4*a)/5
    check(all(sum(p[i][k]*p[k][j] for k in rows) == p[i][j] == p[j][i]
              for i, j in product(rows, repeat=2)))
    events = []
    for occupied in combinations(rows, n):
        w = det([[p[i][j] for i in occupied] for j in occupied])
        mismatch = [int((i in occupied) != (i % 2 == 0)) for i in rows]
        check(w >= 0 and sum(mismatch) % 2 == 0)
        if w:
            events.append((w, mismatch))
    check(sum(w for w, _ in events) == 1)
    large = 0
    for t in range(2, size, 2):
        x = [row[:t] for row in p[:t]]
        cross = sum(p[i][j]**2 for i in range(t) for j in range(t, size))
        check(cross == v(x))
        law = [(w, sum(d[:t]), sum(d[t:])) for w, d in events]
        a, b = (sum(row[0]*row[i] for row in law) for i in (1, 2))
        cov = sum(w*i*j for w, i, j in law)-a*b
        prob = sum(w for w, i, j in law if i % 2)
        check(1-2*prob == parity(x))
        check(abs(cov) <= cross <= b)
        check(prob*(1+2*cross) >= cross)
        check(cross <= 3*sum(w*j for w, i, j in law if i % 2))
        if cross >= 1:
            large += 1
        for k in range(t, size):
            q = p[k][k] if k % 2 else 1-p[k][k]
            check(q == sum(w*d[k] for w, d in events))
            if not q:
                continue
            sign = -1 if k % 2 else 1
            new = [[x[i][j]+sign*p[i][k]*p[k][j]/q for j in range(t)] for i in range(t)]
            odd = sum(w*d[k] for w, d in events if sum(d[:t]) % 2)/q
            check(1-2*odd == parity(new))
            check(abs(v(new)-cross) <= F(1, 4))
            if cross >= 1:
                check(odd >= F(1, 3))
    return large


def envelope():
    for y in (F(1, 21), F(3, 4), F(1), F(8, 7), F(9)):
        c, d = (y+1/y)/2, (y-1/y)/2
        for k in range(-17, 18, 2):
            check(y**k >= c+k*d)
        for i, j in product(range(1, 10, 2), repeat=2):
            # Even powers on either side of an odd central power.
            check((j*y**(-i)+i*y**j)/(i+j) >= c)
            if y <= 1:
                check(((j+1)*y**(-i)+i*y**j)/(i+j+1) >= c)
    for k in range(1, 33):
        q = F(k, 32)
        for a in (F(), q*(1-q)/3, q*(1-q)):
            check(abs(q-q*q-2*a) <= F(1, 4))
        check(q/(1+2*q) >= q/3)
    check(1+F(3, 2)+F(9, 8) > 3)


if __name__ == "__main__":
    check(sum(occupation(n, s) for n, s in product((2, 3, 4), range(-1, 12))) > 0)
    envelope()
    print("Overlap separate covariance terms:", count, "exact assertions")
