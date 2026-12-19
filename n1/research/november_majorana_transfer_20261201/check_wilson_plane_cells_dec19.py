"""Exact ordered Wilson rectangle cuts, list and signed-cost checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

src = run_path(str(Path(__file__).with_name("check_wilson_plane_form_dec19.py")))
loop, run, mul, inv, conj, one, sq, sub = (src[name] for name in
    ("loop", "run", "mul", "inv", "conj", "one", "sq", "sub"))
counts = Counter()


def check(label, test):
    if not test:
        raise AssertionError(label)
    counts[label] += 1


def partitions():
    # Both cuts and signs. Parent is a based loop in a nonabelian group.
    for w, h, dx, dy in product(range(2, 7), range(2, 7), (-1, 1), (-1, 1)):
        whole = loop(0, 0, dx*w, dy*h)
        for i, j in product(range(1, w), range(1, h)):
            first, second = dx*i, dy*j
            a = loop(0, 0, first, second)
            b = loop(0, second, first, dy*h-second)
            c = loop(first, 0, dx*w-first, second)
            d = loop(first, second, dx*w-first, dy*h-second)
            left = mul(a, conj(run(0, 0, 1, second), b))
            right = mul(c, conj(run(first, 0, 1, second), d))
            check("four parts", mul(conj(run(0, 0, 0, first), right), left) == whole)
            inputs = ((a, i*j), (b, i*(h-j)), (c, (w-i)*j), (d, (w-i)*(h-j)))
            vals = [sq(sub(one, p))/z for p, z in inputs]
            check("area", sum(z for _, z in inputs) == w*h)
            check("chord", sq(sub(one, whole))/(w*h) <= sum(vals))
            check("indicator", sq(sub(one, whole))/(4*w*h) <= max(vals))


def patterns():
    for mask in range(16):
        bits = [(mask >> k) & 1 for k in range(4)]
        for m in range(1, 11):
            for exponent in (1, 2, 4):
                err = F(1, m**4)
                q = min(1, err+sum(bits))
                rhs = 1+m*err
                for bit in bits:
                    rhs *= 1+m*bit
                check("positive majorant", (1+m*q)**exponent <= rhs**exponent)
                for bit in bits:
                    check("sublist", (1+m*bit)**exponent <= 1+15*m**4*bit)
    # A signed functional need not respect a pointwise positive bound.
    check("signed counterexample", abs(2*1-1*0) > abs(2*1-1*1))
    for cells in range(1, 9):
        for t in (F(1, 3), F(1, 10), F(1, 101)):
            mass = sum(t**sum(j) for j in product(range(3), repeat=cells))
            check("sector series", mass == (1+t+t*t)**cells < (1-t)**(-cells))


def geometry():
    for length in range(2, 11):
        for n in range(8*length, 32*length):
            nL = 2*(n//(2*length))
            j, rem = divmod(n, length)
            grid = [length]*(j-1)+[length+rem]
            check("ordinary period", n-2*length < length*nL <= n)
            check("power", sum(F(d, n) for d in grid) == 1)
            powers = [F(1, 2*(n//(2*d))) for d in grid]
            check("long interval", sum(powers) <= 1+F(8*length, n))
            rows = [((i+1)*7+n) % 11 for i in range(j)]
            check("rows", sum(k*p*2*(n//(2*d))
                              for k, p, d in zip(rows, powers, grid)) == sum(rows))
            walls = {i*length for i in range(j)}
            for r in range(1, 6):
                hit = sum(any((offset+x) % n in walls for x in range(-r, r+1))
                          for offset in range(n))
                check("translated cut", hit*length <= (2*r+1)*n)
    for n in range(5, 40):
        # Twice the coordinates to include both sites and midpoints.
        for x in range(2*n):
            cut = sum((x-(2*i+1)) % n == 0 for i in range(n))
            check("opposite mirrors", cut <= 2)
            copies = 0
            for i in range(n):
                y = (x-2*i-1) % (2*n)
                for side in (1, -1):
                    # The two preimages agree on a mirror.
                    copies += sum(min((side*z) % (2*n), (-side*z) % (2*n)) ==
                                  (side*y) % (2*n) for z in range(2*n))
            check("fair", copies == 2*n)


def powers():
    for ell in range(2, 60):
        beta = ell**200
        for order in (6, 10, 11, 80, 100):
            u = F(ell**order, beta)
            r = ell/u
            s = F(ell, u*ell**100)
            check("support", r**5*ell/beta**20 <= F(ell**6, beta**15))
            check("counts", ell**4/u**4 <= beta**5)
            check("inverse length", s/r == F(1, ell**100))
            check("short scale", s**4*(u*ell**8/beta+F(ell**17, beta**2)) ==
                  F(ell**12, (beta*u)**3)+F(ell**21, (beta*u)**4))
            check("rank power", ell**3/u <= F(beta, ell**3))
            check("curvature", F(ell**6, beta*u) <= 1)
        for i in range(1, 25):
            dim = sum(k*k for k in range(1, i+2))
            check("Haar space", dim <= (i+1)**3)
    for j in (3, 6, 10, 12, 25, 100, 1000, 100000):
        sigma = F(1, 16*j)
        a = max(10**8, 1000/sigma)
        check("step", 5*sigma*a >= 105 and F(3*a, 200000) >= 105)
        check("range", a*(F(1, 40000)-F(1, 50000)) > 5)
        check("last", 1-2*sigma-(1-8*sigma) == 6*sigma)
        check("weight", 1+a+5 < 2*a < 30*a-5)


if __name__ == "__main__":
    partitions()
    patterns()
    geometry()
    powers()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")
