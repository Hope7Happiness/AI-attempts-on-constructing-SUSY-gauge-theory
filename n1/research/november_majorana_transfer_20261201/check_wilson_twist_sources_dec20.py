"""Finite tests for common static cutoffs at variable source degree."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod

from sympy import Matrix, diag, eye

checks = 0


def check(condition):
    global checks
    if not condition:
        raise AssertionError(checks)
    checks += 1


def cuts():
    # Two multiplicity copies per total label. Kinetic and spatial
    # factors need not commute inside a multiplicity block.
    size = 5
    t = diag(*(Matrix([[2+j, 1], [1, 3+j]]) for j in range(size)))
    u = diag(*(q for j in range(size) for q in ((-1)**j,)*2))

    def low(cutoff):
        return diag(*(int(j//2 <= cutoff) for j in range(2*size)))

    def insertion(h, p):
        return Matrix(2*size, 2*size, lambda i, k:
                      int(abs(int(i)//2-int(k)//2) <= h)*((3*i+7*k+p*i*k+2*p) % 9-4))

    def evaluate(word, projectors):
        r = eye(2*size)
        for i, (x, p) in enumerate(zip(word, projectors)):
            r *= x*p*t*u**(i % 2)
        return r.trace()

    for hs in ((0, 0, 0), (1, 1, 0), (0, 1, 0, 1), (2, 1, 1), (1, 0, 0, 0, 1)):
        n = len(hs)
        ops = [insertion(h, i+1) for i, h in enumerate(hs)]
        one = eye(2*size)
        check(t*ops[0] != ops[0]*t)
        budget = prod(sum(abs(w)**2 for w in x) for x in ops)
        for k in range(sum(hs), size+1):
            small = low(k)
            large = one-small
            keep = one-low(k-sum(hs))
            original = evaluate(ops, [one]*n)
            truncated = evaluate(ops, [small]*n)
            cost = (keep*t**n).trace()
            check(original**2 <= (t**n).trace()**2*budget)
            diff = 0
            for i in range(n):
                ps = [small]*i+[large]+[one]*(n-1-i)
                x = evaluate(ops, ps)
                check(x == evaluate(ops, [p*keep for p in ps]))
                check(x**2 <= budget*cost**2)
                diff += x
            check(original-truncated == diff)
            check(diff**2 <= n*n*budget*cost**2)
    for n in (3, 4, 5):
        for labels in product(range(6), repeat=n):
            h = sum(abs(labels[i]-labels[i-1]) for i in range(n))
            check(max(labels)-min(labels) <= h)
            for k in range(h, 6):
                if max(labels) > k:
                    check(all(j > k-h for j in labels))


def spatial_cost():
    for depth in range(1, 4):
        b = 3**depth
        spatial = []
        for point in product(range(b), repeat=3):
            count = sum(int((x//3**p) % 3 != 0) for x in point for p in range(depth))
            check(count <= 3*depth)
            spatial.append(count)
        for x, count in product(range(b), set(spatial)):
            temporal = sum(int((x//3**p) % 3 != 0) for p in range(depth))
            check(3**(count+temporal+2) <= 9*b**4)
            check(4*count+2 <= 12*depth+2)
        check(F((b**4*9*b**4)**2, b**5) == 81*b**11)
        cb = F(b-1, 2*b)
        check(1/cb <= 3)
        check(F(12*12, 1)/cb + F(12*12, 2)/cb <= 432*2)
    for n in range(1, 20):
        for r in (F(1, 4), 1, 2):
            check(sum(comb(12*n, k)*r**k for k in range(12*n+1)) == (1+r)**(12*n))
    for j, s in product(range(10), repeat=2):
        for f in range(abs(j-s), j+s+1, 2):
            check(abs(f-j) <= s)


if __name__ == "__main__":
    cuts()
    spatial_cost()
    print(checks, "exact checks")
