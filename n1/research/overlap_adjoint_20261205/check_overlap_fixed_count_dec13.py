"""Unconditioned joint arrays with a fixed number of marks."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod

checks = Counter()


def check(key, flag):
    if not flag:
        raise ArithmeticError(key)
    checks[key] += 1


def elem(w, k):
    return sum(prod(c) for c in combinations(w, k))


for j0, seed in product(range(4), range(7)):
    v = [F(0)]*j0+[F(1, 16), F(1, 4), F(1, 2), F(1, 2), F(1)]
    v += [F((seed*i+3) % 7+1, 9) for i in range(3)]
    for h2 in (F(1, 16), F(1, 4)):
        w = [(1-x)/x for x in v if x > h2]
        s = sum(w)
        for k in range(1, 5):
            direct = Counter()
            for a in combinations(range(len(v)), k):
                j = sum(v[i] <= h2 for i in a)
                direct[j] += prod((1-x) if i in a else x for i, x in enumerate(v))
            check("forced", not any(direct[j] for j in range(j0)))
            q = F(37, 5)
            x2 = F(4, 49)
            for j in range(k+1):
                p = sum(prod(1-x if i in a else x for i, x in enumerate(v))
                        for a in combinations([i for i, x in enumerate(v) if x <= h2], j))
                weight = F(factorial(k-j), factorial(k))*(q*x2)**j
                check("undivided", p*elem(w, k-j) == direct[j])
                check("count", factorial(k)*direct[j]*weight/q**k ==
                      x2**j*p*factorial(k-j)*elem(w, k-j)/q**(k-j))
                check("factorial", weight*comb(k, j)*factorial(j) == (q*x2)**j)
                check("loss", max(0, s-k/h2)**j <= factorial(j)*elem(w, j) <= s**j)

for i in range(1, 35):
    b = 3**i
    n = 32*b
    v = n**4
    x = F(2, b+1)
    k = 3*32**4
    q = F(2, 5)*v
    check("rank", k*b**4 == 3*v)
    check("count", x*x*q/k == F(8*b**4, 15*(b+1)**2))
    check("lower", x*x*q/k >= F(2, 15)*b**2)
    # High mass and loss at the b^(-1/3) threshold, cubed.
    check("high", x**3*b <= F(8, b**2))
    check("extension", F(k, v)**3*b**2 == F(27, b**10))
    # At b >= beta^(1/4)*log(beta), log(b)/b^4 decreases.
    l = i+1
    beta = 2**(4*l)
    floor_b = 2**l*l
    check("exceptional powers", F(l, floor_b**4) == F(1, beta*l**3))

for n, seed in product(range(1, 14), range(30)):
    a = [F(1)]+[F((j*j+seed) % 7, 7) for j in range(1, n)]
    f = [F((j*seed+3) % 11-5, 5) for j in range(n)]
    delta = F(1, 5+n)
    b = [x*(1+(-1)**(j+seed)*delta) for j, x in enumerate(a)]
    tv = sum(abs(x/sum(a)-y/sum(b)) for x, y in zip(a, b))/2
    check("signed", abs(sum(z*(x/sum(a)-y/sum(b)) for z, x, y in zip(f, a, b))) <= 2*tv)
    check("relative", tv <= delta/(1-delta))
    check("zero", (1-delta)/(1+delta) <= a[0]*sum(b)/(b[0]*sum(a)) <=
          (1+delta)/(1-delta))
print("Overlap fixed count:", sum(checks.values()), "exact checks passed")
