"""Exact entry, reflection and signed-propagation checks."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

count = 0


def check(condition):
    global count
    if not condition:
        raise AssertionError(count)
    count += 1


def budgets():
    # Powers on X, with beta=X^64. Strict positive gaps absorb all logs.
    beta, radius, degree, fold = 64, 3, 12, 16
    check(radius+degree < fold)
    check(4*fold-F(221, 220)*beta == -F(64, 220))
    check(beta-22-4*radius == 30)
    check(2-60*beta < -59*beta)
    check(3+2*beta < 3*beta)
    for n in range(4, 40):
        for bound in (F(1, 8), F(7), F(1, 500)):
            # Add a small entrywise floor even to exact zeros.
            entries = [F(2*i, n*(n+1))*bound for i in range(n+1)]
            enlarged = [e+bound/F(2**(n+3)) for e in entries]
            check(sum(entries) == bound)
            check(sum(enlarged) <= F(9, 8)*bound)
            for e, a in zip(entries, enlarged):
                check(e/a <= 1 and a > 0)
            if bound == F(1, 8):
                check(2*sum(enlarged) < F(1, 2))
        check(4*F(n, n**59) <= F(1, 2))


def pf(a, ids):
    if not ids:
        return F(1)
    return sum((-1)**(j+1)*a[ids[0]][ids[j]]*pf(a, ids[1:j]+ids[j+1:])
               for j in range(1, len(ids)))


def complement():
    # The shift includes i. Each block is onsite. The unshifted form has a kernel.
    for n in (4, 6, 8):
        ids = tuple(range(n))
        for seed in range(1, 6):
            def skew(i, j):
                if max(i, j) >= n-2 or i == j:
                    return 0
                return (i-j)*(1+((i+j+seed)*(i*j+seed)) % 7)
            a = [[skew(i, j) for j in ids] for i in ids]
            k = [[(i-j)*(1+seed+i//2) if i//2 == j//2 else 0 for j in ids] for i in ids]
            # Use -A and -K directly as the two quadratic exponents.
            check(pf(a, ids) == 0)
            check(pf(a, ids[:-2]) != 0)
            edges = tuple((i, i+1) for i in range(0, n, 2))
            for mask in range(2**n):
                s = {i for i in ids if mask >> i & 1}
                inc = [(i, j) for i, j in edges if i in s or j in s]
                matrix = [[a[i][j]+(k[i][j] if i in s or j in s else 0)
                           for j in ids] for i in ids]
                total = F(0)
                for size in range(len(inc)+1):
                    for subset in combinations(inc, size):
                        chosen = tuple(x for e in subset for x in e)
                        rem = tuple(i for i in ids if i not in chosen)
                        sign = (-1)**sum(x > y for x in chosen for y in rem)
                        total += sign*prod(k[i][j] for i, j in subset)*pf(a, rem)
                check(total == pf(matrix, ids))
                if s == {n-2}:
                    check(total == k[-2][-1]*pf(a, ids[:-2]))


def cycles():
    for n in range(7, 15):
        for steps in product(range(-3, 4), repeat=4):
            path = sum(steps)
            shortest = min(path % n, (-path) % n)
            check(sum(map(abs, steps)) >= shortest)
            if path % n == 0 and path//n % 2:
                check(sum(map(abs, steps)) >= n)
            x, sign = 0, 1
            for step in steps:
                sign *= -1 if x+step < 0 or x+step >= n else 1
                x = (x+step) % n
            check(sign == (-1 if path//n % 2 else 1))


def midpoint():
    for n in range(36, 96):
        t = n//2
        for z in (F(1), F(2592, 2591), F(5, 4), F(3)):
            for r in (z, 1/z):
                f = 1/(r**t+r**(t-n))
                check(2*f*z**(t+1) >= 1)
            if z > 1:
                total = sum(z**(-min(j, n-j)) for j in range(n))
                check(total <= 1+2/(z-1))


if __name__ == "__main__":
    budgets()
    complement()
    cycles()
    midpoint()
    print("Wilson power propagation:", count, "exact assertions")
