"""Exact checks on the Wilson residual box argument."""
from fractions import Fraction as F
from itertools import product
from math import prod

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def tilings():
    for R in range(2, 68):
        for N in range(4*R, 8*R+1):
            q, r = divmod(N, R)
            lengths = [R]*(q-1)+[R+r]
            check(sum(lengths) == N and R <= min(lengths) <= max(lengths) <= 2*R)
    for R in (10, 39, 255, 512):
        for sides in product((R, R+1, 2*R-1), repeat=4):
            for L in (3, 4, 7, 10):
                n = prod(sides)
                cells = prod(t//L for t in sides)
                check(0 <= (n-cells*L**4)*R <= 4*L*n)


def variance():
    for m in range(2, 9):
        for row in product(range(3), repeat=m):
            delta = sum((x-y)**2 for x, y in zip(row, row[1:]))
            var = m*sum(x*x for x in row)-sum(row)**2
            check(0 <= var <= m**3*delta)
    for j in range(1, 40):
        for k in range(2, 10):
            # Admissible rational choices in the strictly positive gap.
            c1, c = F(j+1, 2*j+4), F(j, 2*j+4)
            root_eps = F(1, 2*(j+1))
            a = root_eps/k/4
            check(c1*(1-(root_eps+4*a)**2) > c)
            power = 6*(2*(j+1))**2
            check(power*root_eps**2/3 == 2)


def conditional():
    for n in range(2, 10):
        for p in (F(1, 8), F(1, 16), F(1, 64)):
            # Non-product law with all one-bit conditionals bounded by p.
            rows = {x: (p/2)**sum(x)*(1+int(sum(x) % 2))
                    for x in product((0, 1), repeat=n)}
            z = sum(rows.values())
            for i in range(n):
                for x, w in rows.items():
                    if x[i]:
                        v = rows[x[:i]+(0,)+x[i+1:]]
                        check(w <= p*(w+v))
            for k in range(n+1):
                check(sum(w for x, w in rows.items() if all(x[:k])) <= z*p**k)
                check(sum(w for x, w in rows.items() if sum(x) >= k)
                      <= 2**n*z*p**k)


if __name__ == "__main__":
    tilings()
    variance()
    conditional()
    print("Wilson residual boxes:", count, "exact checks")
