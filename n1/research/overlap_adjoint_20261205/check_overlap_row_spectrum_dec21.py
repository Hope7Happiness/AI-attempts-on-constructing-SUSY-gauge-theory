"""Exact counting and ordered tests for overlap_row_spectrum_dec21."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

hits = Counter()


def check(k, statement):
    if not statement:
        raise ArithmeticError(k)
    hits[k] += 1


def counting():
    for i in range(1, 7):
        a = 3**i
        for h in range(1, a):
            # The other three coordinates are unrestricted and unchanged.
            sizes = Counter()
            for x in range(a):
                y = x+h
                if y >= a:
                    sizes[0] += 1
                else:
                    d = 3
                    while x//d != y//d:
                        d *= 3
                    sizes[d] += 1
                    check("parent", h < d <= a and x//(d//3) != y//(d//3))
            check("boundary", sizes[0] == h)
            for j in range(1, i+1):
                d = 3**j
                check("crossing", d*sizes[d] <= 3*h*a)
        n = 32 * 27 * a
        for offset in (0, 1, n-a, n-1):
            for d in (1, 3, a):
                check("divisibility", n % (54*d) == 0)
                for k in range(27):
                    # Every class is a translate of a lattice of pitch 27d.
                    x = (offset + k*d) % n
                    origin = (x - 12*d) % n
                    check("clearance", all(d < ((x+u-origin) % n) < 26*d
                                           for u in (-d, 0, d, 2*d)))
    for n, d in ((9, 3), (27, 9), (81, 27)):
        for off in range(d):
            roots = Counter((x + j*d + off) % n for x in range(n) for j in range(n//d))
            check("root count", set(roots.values()) == {n//d} and len(roots) == n)
            check("four-dimensional mean", sum(roots.values())**4 == (n**4)*(n//d)**4)


# Signed basis images of three actual adjoint colors.
identity = (1, 2, 3)
rotations = ((2, -1, 3), (1, 3, -2), (3, 1, 2), identity)


def mul(a, b):
    return tuple(a[t-1] if t > 0 else -a[-1-t] for t in b)


def squared(a, b):
    return sum(0 if x == y else 4 if x == -y else 2 for x, y in zip(a, b))


def path(pos, a):
    seq = []
    while a > 1:
        a //= 3
        for i, x in enumerate(pos):
            d = a * ((x//a) % 3)
            if d:
                seq.append((i, d))
    return seq


def walk(start, segments, n):
    x = list(start)
    v = identity
    for i, d in segments:
        for _ in range(d):
            j = (sum((m+2)*(t % n) for m, t in enumerate(x)) + x[(i+1) % 4]**2 + i) % 4
            v = mul(v, rotations[j])
            x[i] += 1
    if (x[3]//n-start[3]//n) % 2:
        v = tuple(-z for z in v)
    return tuple(x), v


def sort_path(start, seq, n):
    seq = list(seq)
    end, old = walk(start, seq, n)
    first = old
    price = steps = 0
    for h in range(len(seq), 0, -1):
        for j in range(h-1):
            if seq[j][0] <= seq[j+1][0]:
                continue
            mid, _ = walk(start, seq[:j], n)
            _, left = walk(mid, seq[j:j+2], n)
            seq[j:j+2] = reversed(seq[j:j+2])
            _, right = walk(mid, seq[j:j+2], n)
            last, new = walk(start, seq, n)
            check("exchange", end == last and squared(old, new) == squared(left, right))
            steps += 1
            price += squared(left, right)
            old = new
    check("Cauchy", squared(first, old) <= steps * price)
    return old, steps, price


def trees():
    check("order", mul(*rotations[:2]) != mul(*rotations[1::-1]))
    for a in (3, 9, 27):
        n = 32*a
        start = (n-2, n-7, 5, n-a//2)
        for i, h, k in product(range(4), (1, 2, a//3, a//2), range(12)):
            x = [(k*k*(j+1) + 2*k+j) % a for j in range(4)]
            x[i] %= a-h
            y = list(x)
            y[i] += h
            d = 3
            while x[i]//d != y[i]//d:
                d *= 3
            mid = tuple(s + (t//d)*d for s, t in zip(start, x))
            lhs = path(x, d) + [(i, h)]
            rhs = path(y, d)
            p, f = walk(start, path(x, a) + [(i, h)], n)
            q, g = walk(start, path(y, a), n)
            check("prefix and thermal sign", p == q and
                  squared(f, g) == squared(walk(mid, lhs, n)[1], walk(mid, rhs, n)[1]))
            u, j, e = sort_path(mid, lhs, n)
            v, l, b = sort_path(mid, rhs, n)
            check("common sort", u == v and squared(f, g) <= (j+l)*(e+b))


def spectrum():
    for q in (4, 5):
        for k in range(1, 161):
            z = F(k, 4096)
            cost = sum(min(F(1, d), z**q*d**(q-1)) for d in (3**j for j in range(17)))
            check("two regimes", cost <= 4*z)
    check("fifth exponent", (33+4) < 5*8 and F(5, 2)/5 == F(1, 2))
    check("fourth exponent", F(5, 2)/4 == F(5, 8) and 1+F(33, 4) < 5+F(33, 4))
    for n in (4, 8, 18):
        data = [(x*x - 7*x + 1) % 13 for x in range(n)]
        def w(x):
            return (-1 if (x//n) % 2 else 1)*data[x % n]
        for l in range(1, 3*n+1):
            def avg(x):
                return F(sum(w(x+j) for j in range(l)), l)
            for i in range(n):
                check("seam smoothing", l*(avg(i+1)-avg(i)) == w(i+l)-w(i))
    for j, h in product(range(-64, 65), range(1, 33)):
        z, t = F(j, 64), F(h, 32)
        # Real and imaginary parts of z/(z-it), including z=0.
        d = z*z + t*t
        val = (1 - t*t/d)**2 + (z*t/d)**2
        check("spectral trace", val == z*z/d and val <= 1)
        check("high bound", int(abs(z) > t) <= 2*val)
    for a in (1, 3, 9, 27, 81):
        r = 12 * 32**4
        check("site row", F(a**4, 12)*12*F(1, a**4) == 1)
        check("trace weight", F(a**4, 12*(32*a)**4) == F(1, r))


if __name__ == "__main__":
    counting()
    trees()
    spectrum()
    print(dict(sorted(hits.items())))
    print("PASS", sum(hits.values()), "exact assertions")
