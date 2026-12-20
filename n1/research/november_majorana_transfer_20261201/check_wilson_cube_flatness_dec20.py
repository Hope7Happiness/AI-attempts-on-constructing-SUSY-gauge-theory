"""Finite checks of the shell selection and local action iteration."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(key, flag):
    if not flag:
        raise AssertionError(key)
    counts[key] += 1


def shells(n):
    planes = set()
    for j in range(-n//4, n//4+1):
        bottom, top = j-n, j+n
        check("strict nesting", -2*n <= bottom < -n//2 and n//2 < top <= 2*n)
        check("disjoint boundary planes", not planes.intersection((bottom, top)))
        planes.update((bottom, top))
    check("boundary count", len(planes) == n+2)
    if n > 8:
        return
    for k in range(3):
        for p in product(range(-n, n+1), repeat=3):
            if p[k] == n or any(abs(p[i]) == n for i in range(3) if i != k):
                continue
            q = tuple(t+int(i == k) for i, t in enumerate(p))
            check("interior endpoint", min(max(map(abs, v)) for v in (p, q)) < n)
            for i in range(3):
                if i != k:
                    check("both adjacent plaquettes", -n <= p[i]-1 < p[i]+1 <= n)


def stop(N, n):
    start = n
    exceptions = F(1, 2)
    factor = F(1)
    vol = 0
    scalar = 0
    inv = 0
    while 8*n <= N:
        check("active shells fit", 4*n <= N//2)
        exceptions += F(n//2+1, (2*n)**5)
        vol += factor*n**3
        scalar += factor
        inv += factor/n
        n *= 4
        factor /= 4**5
    check("final side", N < 8*n <= 4*N)
    check("tail allocation", exceptions < 1)
    check("volume absorption", vol + factor*n**3 <= F(16, 15)*start**3)
    check("tail absorption", scalar + factor <= F(1024, 1023))
    check("inverse absorption", inv <= F(4096, 4095*start))


def run():
    for j in range(2, 12):
        shells(2**j)
    for N in list(range(64, 313, 3)) + [2**j - 1 for j in range(8, 38)]:
        n = 4
        while 4*n <= N:
            stop(N, n)
            n *= 2
    for c, t in product(range(1, 18), range(160)):
        # Maximize c*x^(3/4) - x/4^5. Substitute x=y^4.
        y0 = F(3*c*4**5, 4)
        y = y0*F(t, 80)
        check("Young absorption", c*y**3 - y**4/4**5 <= c*y0**3/4)
    for t in range(2, 81):
        delta = F(1, t**4)
        for r in range(1, 96):
            target = max(4, 2*r, t)
            n = 1 << (target-1).bit_length()
            check("balance", n**3*delta + F(1, n) <= 128*(r**3*delta + F(1, t)))
    for i, j in product(range(1, 45), repeat=2):
        h, eps = F(1, i), F(1, j)
        check("cut comparison", (h + eps)**2 <= 2*(h + eps**2))
    print(dict(counts))
    print("PASS", sum(counts.values()))


if __name__ == "__main__":
    run()
