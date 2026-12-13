"""Discrete Sobolev and simultaneous weighted-row checks."""
from fractions import Fraction as F
from itertools import product
from math import prod

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def sobolev():
    for n in range(2, 6):
        sites = list(product(range(n), repeat=4))
        for k in range(1, 32):
            values = {x: (k+sum((i+k)*j*j for i, j in enumerate(x))) % 9
                      for x in sites}
            norm2 = sum(x*x for x in values.values())
            norm4 = sum(x**4 for x in values.values())
            f3 = sum(x**3 for x in values.values())
            sums = []
            for i in range(4):
                dif2, dif3 = 0, 0
                for x, a in values.items():
                    y = x[:i]+((x[i]+1) % n,)+x[i+1:]
                    b = values[y]
                    dif2 += (a-b)**2
                    dif3 += abs(a**3-b**3)
                check(dif3**2 <= 9*dif2*norm4)
                check(f3**2 <= norm2*norm4)
                sums.append(F(f3, n)+dif3)
            check(norm4**3 <= prod(sums))


def copies():
    for i, j, k in product(range(-5, 6), range(-4, 7), range(11)):
        v = F(k, 10)
        for e1, e2 in product((-1, 1), repeat=2):
            check(i*j*((1+v)+e1*e2*(1-v))/2 ==
                  i*j*(1 if e1 == e2 else v))
            check(i*i*((1+v)+e1**2*(1-v))/2 == i*i)


def similarity():
    # 2x2, H0^{1/2} is positive symmetric, not diagonal in site space.
    def det(a):
        return a[0][0]*a[1][1]-a[0][1]*a[1][0]
    def mat(a, b):
        return [[sum(u*v for u, v in zip(r, c)) for c in zip(*b)] for r in a]
    def inv(a):
        return [[F(a[1][1], det(a)), F(-a[0][1], det(a))],
                [F(-a[1][0], det(a)), F(a[0][0], det(a))]]
    for h, t, w in product(range(2, 12), range(-5, 6), range(1, 13)):
        b = [[h, 1], [1, h+1]]
        p = [[1, 0], [0, 0]]
        a = [[2, 1], [-2, 3]]
        u = [[1-2*t, 0], [2*t, 1]]
        d = [[w, 0], [0, 1]]
        y = mat(mat(b, d), mat(u, mat(inv(d), inv(b))))
        check(det(y) == det(u))
        m = mat(mat(inv(b), p), inv(b))
        check(m[0][0]+m[1][1] == mat(inv(b), inv(b))[0][0])
        q = mat(mat(b, d), mat(a, mat(inv(d), b)))
        check(y == [[int(i == j)-t*mat(q, m)[i][j]
                     for j in range(2)] for i in range(2)])


if __name__ == "__main__":
    sobolev()
    copies()
    similarity()
    print("Wilson residual local rows:", count, "exact checks")
