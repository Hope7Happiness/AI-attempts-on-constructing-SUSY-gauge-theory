"""Finite positive-mass tests for the complementary mean criterion."""
from fractions import Fraction as F
from itertools import product
from random import Random

count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def transpose(a):
    return [list(x) for x in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def add(a, b, h=1):
    return [[x+h*y for x, y in zip(r, c)] for r, c in zip(a, b)]


def eye(v):
    return [[F(a)*(i == j) for j in range(len(v))] for i, a in enumerate(v)]


def gauss(a, invert=False):
    n = len(a)
    b = [list(map(F, r))+s for r, s in zip(a, eye([1]*n))]
    i = 0
    for j in range(n):
        k = next((k for k in range(i, n) if b[k][j]), None)
        if k is None:
            continue
        b[i], b[k] = b[k], b[i]
        d = b[i][j]
        b[i] = [x/d for x in b[i]]
        for k in range(n):
            if k != i and b[k][j]:
                b[k] = [x-b[k][j]*y for x, y in zip(b[k], b[i])]
        i += 1
    if invert:
        check(i == n)
        return [row[n:] for row in b]
    return i


def circle():
    rng = Random(8123)
    for n in (5, 7, 9):
        unit = eye([1]*n)
        for k in range(12):
            tmp = [[F(rng.randint(-6, 6)) for j in range(n)] for i in range(n)]
            h = add(tmp, transpose(tmp), -1)
            if k % 2:
                # Include two exact zeros, with a nontrivial rational rotation.
                d = gauss(add(unit, h), True)
                for i in range(n):
                    for j in range(n):
                        if i < 2 or j < 2:
                            d[i][j] = 0
                # The remaining compression need not obey the circle, so
                # use a fresh inverse on its orthogonal complement.
                block = gauss([row[2:] for row in add(unit, h)[2:]], True)
                for i in range(2, n):
                    d[i][2:] = block[i-2]
                o = mul(add(unit, h, -1), gauss(add(unit, h), True))
                d = mul(mul(o, d), transpose(o))
            else:
                d = gauss(add(unit, h), True)
            check(add(d, transpose(d)) == add(mul(d, transpose(d)), mul(d, transpose(d))))
            one = add(unit, d, -1)
            v = mul(transpose(d), d)
            for size in (1, 2):
                def multiplier(x, y):
                    root = eye([x]*size+[y]*(n-size))
                    m = mul(root, root)
                    z = add(d, mul(one, m))
                    l = mul(mul(root, gauss(z, True)), mul(one, root))
                    gram = mul(l, transpose(l))
                    check(add(l, transpose(l)) == add(gram, gram))
                    return gram

                mass = F(1, 4)
                baseline = multiplier(F(1, 2), F(1, 2))
                disc = add(unit, v, -1)
                scaled = eye([mass**2]*n)
                check(mul(baseline, add(v, mul(scaled, disc))) == mul(scaled, disc))
                for x in (F(1, 3), F(1)):
                    a = multiplier(x, F(1, 2))
                    diff = [row[size:] for row in add(a, baseline, -1)[size:]]
                    check(gauss(diff) <= 2*size)
                    check(sum(a[i][i] for i in range(size, n)) >=
                          mass**2*(sum(mul(v, disc)[i][i] for i in range(n))-F(3*size, 4)))
    for b in (9, 27, 81, 243, 729):
        n, r = 12*(32*b)**4, 12*32**4
        check(F(n, 128)-F(3*r, 4) >= F(n, 256))


def calibration():
    rng = Random(8702)
    for rank, i, k in product((2, 4, 6, 8), range(1, 21), range(4)):
        s = F(i, 20)
        t = F(1, 50+k)
        # Choose the probabilities at the calibrated (s,t), with A mean one.
        q = {(a, b): F(rng.randint(1, 4), 10000*rank**3)
             for a in range(rank+1) for b in range(7) if (a+b) % 2 == 0}
        q[0, 0] = q[2, 0] = 0
        q[2, 0] = (1-sum(a*w for (a, b), w in q.items()))/2
        q[0, 0] = 1-sum(q.values())
        lam = sum(b*w for (a, b), w in q.items())
        check(min(q.values()) > 0 and 0 < lam <= F(1, 4*rank))
        check(sum(a*w for (a, b), w in q.items()) == 1)
        va = sum((a-1)**2*w for (a, b), w in q.items())
        vb = sum((b-lam)**2*w for (a, b), w in q.items())
        cov = sum((a-1)*(b-lam)*w for (a, b), w in q.items())
        check(vb >= lam*(1-lam))
        check(abs(cov/vb) <= rank/(1-lam))
        check(va-cov**2/vb > 0)
        check(sum((a-1-cov/vb*(b-lam))**2*w for (a, b), w in q.items())
              == va-cov**2/vb)
        h = {(a, b): w/s**a/t**b for (a, b), w in q.items()}
        ratio = sum(w for (a, b), w in h.items() if not b)/h[0, 0]
        check(F(3, 8)/s**2 <= ratio <= 2/(1-lam)/s**rank)
        check(q[0, 0] >= (1-lam)/2)
        check(sum(w for (a, b), w in q.items() if b) <= lam)
        check(lam*h[0, 0] <= t*sum(h.values()))
        for j in range(1, 15):
            check(j*t**j <= t)
            if s*s < F(3, 8):
                check(2*j*s**(2*j) <= 2*s*s)


if __name__ == "__main__":
    circle()
    calibration()
    print("Overlap fixed complement:", count, "exact assertions")
