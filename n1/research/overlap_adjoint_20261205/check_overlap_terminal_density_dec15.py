"""Exact tests of the affinity and physical-volume upper bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


def cells():
    for n in (2, 4, 6, 8):
        for j in range(1, 7):
            b = 3**j
            N = 32*b
            modes = b**(4*n)
            for v in (1, 2, 9):
                # product cell law sqrt(lambda)=b^(-2n)
                # flat full-grid law sqrt(mu)=v*N^(-2n)
                root = F(v*modes, b**(2*n)*N**(2*n))
                check("cell", root**2 == F(v*v, 32**(4*n)))
                x = F(2, b+1)
                A = F(v*v, x*x)
                check("scalar", x**n*A**(n//2) == v**n)
            # An isolated site of mass one gives affinity squared 1/modes.
            check("atom", F(1, b**(2*n))**2 == F(1, modes))
            # A probability supported diagonally in identical cells.
            diagonal = b**4
            check("singular", F(diagonal, modes) == F(1, b**(4*(n-1))))
        law = range(1, n+2)
        ordered = sum(prod(t) for t in permutations(law, n))
        fixed = sum(prod(t) for t in combinations(law, n))
        check("factorial", ordered == factorial(n)*fixed)


def variational():
    for s, t in product(range(8), repeat=2):
        for i in range(1, 11):
            g = F(2*i, i+3)
            cost = (s*s*g+t*t/g)/2
            check("upper", cost-s*t == (s*g-t)**2/(2*g))
            if s*t:
                opt = F(t, s)
                check("attain", (s*s*opt+t*t/opt)/2 == s*t)
            else:
                u = F(i) if not s else F(1, i)
                check("boundary", (s*s*u+t*t/u)/2 == F(s*s+t*t, 2*i))
    # Coarsening cannot decrease the affinity for a finite partition.
    for seed in range(12):
        p = [(j+seed) % 13 for j in range(16)]
        q = [(2*j+seed**2) % 11 for j in range(16)]
        for i in range(1, 17):
            lhs = sum(a*b for a, b in zip(p[:i], q[:i]))
            rhs = sum(a*a for a in p[:i])*sum(b*b for b in q[:i])
            check("partition", rhs-lhs**2 == sum(
                (p[u]*q[v]-p[v]*q[u])**2 for u, v in combinations(range(i), 2)))


def exponents():
    allowed = set()
    for n, r in product(range(2, 22, 2), range(1, 10)):
        if r*(n-1) <= 4:
            allowed.add((n, r))
            check("budget", r*n*(n-1)//2 <= 2*n)
        else:
            check("over", r*n*(n-1)//2 > 2*n)
    check("range", allowed == {(2, 1), (2, 2), (2, 3), (2, 4), (4, 1)})
    for m, j in product(range(8), range(1, 21)):
        r = F(1, 2**j)
        for t in (F(1), F(1, 2), F(1, 7)):
            check("tail", (r*t)**8 <= r**(8-m)*(r*t)**m)


if __name__ == "__main__":
    cells()
    variational()
    exponents()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
