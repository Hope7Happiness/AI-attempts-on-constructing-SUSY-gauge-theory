"""Exact compressed determinants and sector counting."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def minor(a, i, j):
    return [[x for k, x in enumerate(r) if k != j]
            for l, r in enumerate(a) if l != i]


def det(a):
    if not a:
        return F(1)
    return sum((-1)**j*x*det(minor(a, 0, j))
               for j, x in enumerate(a[0]) if x)


def subsets(n):
    for k in range(n+1):
        yield from combinations(range(n), k)


def determinants():
    for n in range(1, 5):
        for j in range(8):
            a = [[F(1+2*j+i if i == k else (3*i-2*k+j) % 5-2)
                  for k in range(n)] for i in range(n)]
            d = det(a)
            if not d:
                continue
            inv = [[(-1)**(k+i)*det(minor(a, k, i))/d
                    for k in range(n)] for i in range(n)]
            for s in subsets(n):
                for h in (F(-1), F(-1, 40), F(1, 7), F(2)):
                    b = [[a[i][k]+h*(i == k and i in s) for k in range(n)]
                         for i in range(n)]
                    small = [[int(i == k)+h*inv[i][k] for k in s] for i in s]
                    check(det(b) == d*det(small))
    check(det([[F(1)-1]]) == 0)


def sector_sum():
    for n, r in product(range(1, 10), (F(1, 12), F(1, 16), F(1, 32))):
        weights = [r**(i % 4+1) for i in range(n)]
        total = sum(prod(weights[i] for i in s) for s in subsets(n) if s)
        check(total == prod(1+x for x in weights)-1)
        check(total <= (1+r)**n-1)
        if n*r <= F(1, 2):
            check(total <= 2*n*r)
        for s in subsets(n):
            if s and len(s)*r <= F(1, 2):
                check(prod(1-weights[i] for i in s) >= F(1, 2))
                check(prod(weights[i] for i in s) <=
                      2*r**len(s)*prod(1-weights[i] for i in s))


if __name__ == "__main__":
    determinants()
    sector_sum()
    print("Wilson defect cost:", count, "exact checks")
