"""Exact finite diagnostics for Wilson exterior norms and spectral bounds."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb
from random import Random

count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def pfaffian(a):
    @lru_cache(None)
    def pf(indices):
        if not indices:
            return 1
        return sum((-1)**(j+1)*a[indices[0]][indices[j]]
                   * pf(indices[1:j]+indices[j+1:]) for j in range(1, len(indices)))
    return pf


def interpolate():
    rng = Random(481806)
    for h in range(1, 6):
        keys = tuple(range(2*h))
        for size in range(1, 2*h, 2):
            for _ in range(5):
                m = [[rng.randint(-40, 40) for j in keys] for i in keys]
                a = [[m[i][j]-m[j][i] for j in keys] for i in keys]
                bound = max(sum(map(abs, row)) for row in a)
                pairs = [(i, j) for i in keys for j in keys if i < size <= j]
                cross = max(abs(a[i][j]) for i, j in pairs)
                check(len(pairs) == size*(2*h-size))
                for t in map(F, [0, F(1, 4), F(2, 3), 1]):
                    def scale(i, j, x):
                        return x if (i < size) != (j < size) else 1

                    def kernel(x):
                        return pfaffian([[a[i][j]*scale(i, j, x)
                                          for j in keys] for i in keys])

                    pf = kernel(t)
                    check(abs(pf(keys)) <= bound**h)
                    check(abs(pf(keys)) <= t*len(pairs)*cross*bound**(h-1))
                    check(kernel(0)(keys) == 0)
                    derivative = sum((-1)**(i+j+1)*a[i][j]
                                     * pf(tuple(k for k in keys if k != i and k != j))
                                     for i, j in pairs)
                    # Differentiate the degree <= h polynomial by forward differences.
                    values = [kernel(t+j)(keys) for j in range(h+1)]
                    test = 0
                    for j in range(1, h+1):
                        values = [y-x for x, y in zip(values, values[1:])]
                        test += F((-1)**(j-1), j)*values[0]
                    check(test == derivative)
                    check(abs(derivative) <= len(pairs)*cross*bound**(h-1))


def seams():
    for n in range(3, 55):
        for s in range(n-1):
            # Support 0 through s. The seam can have one endpoint on
            # the support when there is only one unused site.
            left = (s+n-1)//2

            def dist(j):
                return 0 if j <= s else min(j-s, n-j)

            check(min(dist(left), dist(left+1)) == (n-s-1)//2)
            check(2*min(dist(left), dist(left+1)) >= n-s-2)
            for j in range(n):
                d = dist(j)-dist((j+1) % n)
                check(abs(d) <= 1)
                check(abs(F(11, 10)**d-1) <= F(1, 10))
    for j, h in product(range(17), range(41)):
        eps = F(j, 128)
        cost = 1/((1-eps)*(1-2*eps))
        check(cost <= 2)
        check(192*cost+384*2 <= 1536)
        check(cost*8*comb(2*h, 2) <= 16*comb(2*h, 2))


def spectra():
    for n, v in product(range(8, 83), range(1, 13)):
        q = F(v, 12)
        t = n//2
        for r in (q, 1/q, (1+q)/2, 2/(1+q)):
            f = r**t/(1+r**n)
            check(q**(n-t) <= 2*f)
            check((1+r**n)*f == r**t)
            check(1 <= 2*f/q**(n-t))


if __name__ == "__main__":
    interpolate()
    seams()
    spectra()
    print("Wilson exterior edge:", count, "exact assertions")
