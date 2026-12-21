"""Exact tree, carry, seam, residue, interpolation and grid power tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

checks = Counter()


def test(key, value):
    if not value:
        raise AssertionError(key)
    checks[key] += 1


def runs(point, side):
    result = []
    while side > 1:
        side //= 3
        for mu, x in enumerate(point):
            digit = (x//side) % 3
            if digit:
                result.append((mu, digit*side))
    return result


def sorted_path(path, length):
    path = list(path)
    swaps = []
    for j in range(1, len(path)):
        k = j
        while k and path[k-1][0] > path[k][0]:
            start = [0]*4
            for i, d in path[:k-1]:
                start[i] += d
            i, d = path[k-1]
            m, f = path[k]
            test("rectangle", i != m and start[i]+d < length and start[m]+f < length)
            swaps.append((i, m, tuple(start), d, f))
            path[k-1], path[k] = path[k], path[k-1]
            k -= 1
    return tuple(sum(d for i, d in path if i == m) for m in range(4)), swaps


def tree():
    for b in (1, 3, 9):
        counts = Counter()
        for x in product(range(b), repeat=4):
            left = runs(x, b)
            for mu in range(4):
                if x[mu] == b-1:
                    counts[0] += 1
                    continue
                y = tuple(v+int(mu == i) for i, v in enumerate(x))
                right = runs(y, b)
                L, t = 3, 1
                while x[mu]//L != y[mu]//L:
                    t += 1
                    L *= 3
                counts[L] += 1
                low = tuple(i % L for i in x)
                high = tuple(i % L for i in y)
                a, c = runs(low, L), runs(high, L)
                test("prefix", left[:len(left)-len(a)] == right[:len(right)-len(c)])
                test("suffix", left[len(left)-len(a):] == a and right[len(right)-len(c):] == c)
                end1, r1 = sorted_path(a+[(mu, 1)], L)
                end2, r2 = sorted_path(c, L)
                test("endpoint", end1 == end2 == high)
                test("swaps", len(r1)+len(r2) <= (4*t+1)**2)
        test("boundary", counts.pop(0) == 4*b**3)
        for L, value in counts.items():
            test("least side", value == 8*L**3*(b//L)**4)
    # Larger digit carries and paths crossing a shifted time boundary.
    for b in (3, 9, 27, 81, 243):
        N = 32*b
        for origin in (0, 1, N-1, N-b//2):
            for z in range(b-1):
                def wraps(w):
                    return ((origin+w)//N) % 2
                test("seam", (wraps(z)+int((origin+z) % N == N-1)) % 2 == wraps(z+1))
                x = (b-1, b//2, b//3, z)
                y = (*x[:3], z+1)
                test("lift", sorted_path(runs(x, b)+[(3, 1)], b)[0] == y)
                test("translated length", sum(v for _, v in runs(y, b)) == sum(y))


def residues():
    for j in range(2, 9):
        N = 32*3**j
        for level in range(1, j-1):
            L = 3**level
            test("divisibility", N % (18*L) == 0 and (N//(9*L))**4*9**4 == (N//L)**4)
            for residue in range(9):
                start = (residue-4)*L
                test("margin", start < residue*L-L and (residue+1)*L+L < start+9*L)
            rectangles = 6*(L*(L-1)//2)**2*L**2
            test("choice bound", rectangles <= 2*L**6)
    for p in range(1, 18):
        for half in range(2, 4):
            exponent = Q(1, half)
            test("small", Q(3, 2)*exponent-Q(3, 4) <= (0 if half == 2 else Q(-1, 4)))
            test("first moment", exponent-Q(3, 4) <= Q(-1, 4))
        test("interpolation", (p-1)*Q(0, p)+Q(-1, 6*p) < 0)
    for r, ell in product(range(1, 7), range(6)):
        k = 3*r+ell
        # Select the three equations for each ordered triple then restore internal orders.
        choices = factorial(ell)
        for j in range(r):
            choices *= comb(k-3*j, 3)*factorial(3)
        test("alternating minors", choices == factorial(k))
        test("powers", 3*k+5*ell-r == 8*(r+ell))
        for b1, b2 in product((1, 3, 9, 27), repeat=2):
            N = 32*81
            test("width", Q(1, b1**3*b2**5) == Q((N//b1)**3*(N//b2)**5, N**8))


if __name__ == "__main__":
    tree()
    residues()
    print(dict(checks))
    print("PASS", sum(checks.values()), "exact assertions")
