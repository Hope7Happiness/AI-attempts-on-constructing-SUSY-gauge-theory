"""Exact checks for contact bounds at a union of pair diagonals."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod

checks = Counter()


def test(key, ok):
    if not ok:
        raise AssertionError(key)
    checks[key] += 1


def step(t):
    # Polynomial interpolation with eight continuous derivatives at both ends.
    if t <= 1:
        return F(0)
    if t >= 2:
        return F(1)
    return sum(comb(17, k)*(t-1)**k*(2-t)**(17-k) for k in range(9, 18))


def shells():
    radii = [F(1, 4*2**i) for i in range(21)]
    for j in range(16):
        for u in (0, F(1, 2), 1, F(6, 5), F(13, 10), 2, 4, 8, 16):
            a = u*radii[j]
            if a > 1:
                continue
            q = (a*a, (a+F(1, 7))**2, F(1, 49))
            chi = [prod(step(x/(r*r)) for x in q) for r in radii]
            increments = [b-a0 for a0, b in zip(chi, chi[1:])]
            test("monotone", min(increments) >= 0 and chi[-1] == int(a > 0))
            active = [r for r, v in zip(radii, increments) if v]
            test("overlap", len(active) <= 2)
            test("support", all(r*r/4 <= min(q) <= 2*r*r for r in active))
            for m in range(9):
                mass = chi[0]+sum(r**m*v for r, v in zip(radii, increments))
                test("lower", 0 <= mass <= 1 and (mass**2 >= (min(q)/16)**m
                                                  if a else mass == 0))


def jets():
    # Local real displacements with chord proxy equal to its linear lower bound.
    # F(X) is the eighth power of the linear form with weights 1,2,3,4.
    for j in range(1, 10):
        for k in (j, j+2, 2*j):
            for l in (1, 2, 4):
                x = (F(0), F(1, 512*2**j), F(1, 128), F(1, 128)+F(1, 512*2**k))
                x = tuple(l*y for y in x)
                value = sum((i+1)*a for i, a in enumerate(x))
                test("chart", 0 < value < 1)
                h = {(i, t): 4*(x[t]-x[i]) for i, t in combinations(range(4), 2)}
                small = min(h.values())
                test("simultaneous", small > 0 and max(h.values())**2 < F(1, 4))
                for m in range(9):
                    weights = {p: v**(-2*(m+1)) for p, v in h.items()}
                    total = sum(weights.values())
                    R = [0, 0]
                    for p, v in h.items():
                        w = weights[p]/total
                        i, t = p
                        inc = (t+1)*(x[t]-x[i])
                        jet = [comb(8, b)*(value-inc)**(8-b)*inc**b for b in range(9)]
                        test("Taylor", sum(jet) == value**8)
                        for idx, order in enumerate((m, m+1)):
                            test("weight", w*v**order <= small**order)
                            R[idx] += w*(value**8-sum(jet[:order]))
                    test("order m", 0 <= R[1] <= R[0] <= 6*256*small**m)
                    test("order m+1", R[1] <= 6*256*small**(m+1))


def powers():
    # N=32*3^(2j), N/2 is a square. Use growth N^(2rM)/sqrt(N/2).
    for d in range(2, 10):
        M = comb(d, 2)
        for r in range(1, 6):
            m = 2*r*M
            for j in range(7):
                N = 32*3**(2*j)
                root = 4*3**j
                a = F(N**m, root)
                test("degree", N > 2*d and 2*root*root == N)
                test("weighted upper", a*F(8*(d-1), N)**m == F((8*(d-1))**m, root))
                test("endpoint", a*F(4, N)**m == F(4**m, root))
                test("one lower", a*F(4, N)**(m-1) == 2*root*4**(m-1))


if __name__ == "__main__":
    shells()
    jets()
    powers()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
