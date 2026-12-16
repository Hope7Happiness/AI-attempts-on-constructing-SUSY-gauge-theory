"""Exact finite examples for the Wilson point bound. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

checks = Counter()


def check(group, statement):
    if not statement:
        raise AssertionError(group)
    checks[group] += 1


def geometry():
    # All positions of an interval crossing the aligned grid, including tails.
    for k in range(1, 24):
        for n in range(k, 9*k + 1):
            covers = [sum(i < x+k and i+k > x for i in range(0, n+1-k, k))
                      for x in range(n-k+1)]
            check("four-dimensional touches", max(covers)**4 <= 16)
    for eps_inv in range(2, 28):
        eps = F(1, eps_inv**2)
        g = F(1, eps_inv**17)
        L = eps_inv**2
        R = eps_inv**16
        h0 = 3*g**2
        d = eps*g**2
        check("dense count", L**4 / (eps * R**4) == eps**27)
        check("codimension budget", (g**2/d**2)*eps**27 == eps**8)
        check("retained loss", g**4 / (eps**2*d) == eps**14)
        check("Neumann window", h0 * R**2 == 3*eps)
        check("local norm", F(1, L)**2 == eps**2)
        for k in range(0, 9):
            b = F(k, 8)*(h0-d)
            m = b+d-h0
            for p in range(9):
                tau = F(p, 8)
                dt = d+(1-tau)*b
                check("extra tilt", m+h0-tau*(b+d/2) >= dt/2 > 0)
    for L in range(1, 22):
        for N in range(L+1, 127):
            for lo, hi in ((1, L), (L, N)):
                steps = [lo]
                while steps[-1] < hi:
                    steps.append(min(2*steps[-1], hi))
                check("telescoping", sum(F(1, s) for s in steps[:-1]) <= F(2, lo))


def walks():
    # Twice the scalar or signed Neumann walk adjacency in 4D.
    # Nonconstant signs include plaquette frustration.
    for size in [(2, 2, 2, 2), (2, 2, 2, 3), (2, 2, 3, 3), (2, 3, 3, 4)]:
        sites = list(product(*(range(s) for s in size)))
        index = {x: j for j, x in enumerate(sites)}
        edges = []
        for x in sites:
            nbr = []
            for i, delta in product(range(4), (-1, 1)):
                y = x[:i] + (x[i]+delta,) + x[i+1:]
                if y not in index:
                    nbr.append((index[x], 1))
                else:
                    nbr.append((index[y], (-1)**sum(x[:i])))
            edges.append(nbr)
        for start in range(len(sites)):
            scalar = [int(q == start) for q in range(len(sites))]
            signed = scalar[:]
            for n in range(1, 9):
                scalar = [sum(scalar[j] for j, _ in row) for row in edges]
                signed = [sum(signed[j]*s for j, s in row) for row in edges]
                check("held walk", sum(scalar) == 8**n)
                check("trace domination", abs(signed[start]) <= scalar[start])


def det(a):
    if not a:
        return 1
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in a[1:]])
               for j, x in enumerate(a[0]) if x)


def restore():
    # Noncommuting rational matrices. U A' = A and det U = Delta.
    rng = Random(91)
    for n in range(2, 6):
        for seed in range(10):
            T = [[F(rng.randrange(-2, 3) + 16*(i == j)) for j in range(n)]
                 for i in range(n)]
            for z in (-2, 0, 1, 2):
                for S in combinations(range(n), seed % (n+1)):
                    D = [F(i+1, 2) for i in range(n)]
                    def inv(mat):
                        d = det(mat)
                        return [[(-1)**(i+j)*det([r[:i]+r[i+1:] for r in
                                 mat[:j]+mat[j+1:]])/d for j in range(n)]
                                for i in range(n)]
                    def weight(mat):
                        a = inv(mat)
                        return [[D[i]*D[j]*a[i][j] for j in range(n)]
                                for i in range(n)]
                    Tz = [[T[i][j]-z*(i == j and i in S)
                           for j in range(n)] for i in range(n)]
                    A, Az = weight(T), weight(Tz)
                    U = [[(i == j)-z*A[i][j]*(j in S)/D[j]**2
                          for j in range(n)] for i in range(n)]
                    check("determinant divisor", det(U)*det(T) == det(Tz))
                    check("ordered product", all(sum(U[i][k]*Az[k][j]
                          for k in range(n)) == A[i][j]
                          for i, j in product(range(n), repeat=2)))


if __name__ == "__main__":
    geometry()
    walks()
    restore()
    print(dict(checks))
    print(sum(checks.values()), "checks passed")
