"""Finite rational identities for overlap_row_resolvent_dec21, not gauge quadrature."""

from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(name, pred):
    if not pred:
        raise AssertionError(name)
    counts[name] += 1


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(row, col)) for row, col in zip(a, b))


def scale(x, a):
    return tuple(tuple(x * v for v in row) for row in a)


def sub(a, b):
    return add(a, scale(-1, b))


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    cols = transpose(b)
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in cols) for row in a)


def unit(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def norm2(a):
    return sum(x * x for row in a for x in row)


def inverse(a):
    n = len(a)
    rows = [list(map(F, u + v)) for u, v in zip(a, unit(n))]
    for j in range(n):
        i = next(i for i in range(j, n) if rows[i][j])
        rows[i], rows[j] = rows[j], rows[i]
        rows[j] = [x / rows[j][j] for x in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [x - rows[i][j] * y for x, y in zip(rows[i], rows[j])]
    out = tuple(tuple(row[n:]) for row in rows)
    check("two-sided inverse", mul(a, out) == mul(out, a) == unit(n))
    return out


def real_form(a, w=0):
    """Realification of a+i*w I, listing real coordinates first."""
    ident = unit(len(a))
    return (tuple(r + s for r, s in zip(a, scale(-w, ident))) +
            tuple(r + s for r, s in zip(scale(w, ident), a)))


def translation(n, k, seam):
    return tuple(tuple(int((i + k) % n == j) * (seam if ((i + k) // n) % 2 else 1)
                       for j in range(n)) for i in range(n))


def periodic_kernels():
    for n, seam in product((3, 6, 10), (1, -1)):
        kernel = {j: (j * j + 2 * j - 1) % 7 - 3 for j in range(-33, 34)}
        k = scale(0, unit(n))
        for j, v in kernel.items():
            k = add(k, scale(v, translation(n, j, seam)))
        y = tuple(tuple((i + 1) ** 2 * int(i == j) for j in range(n)) for i in range(n))
        for h in range(-3 * n, 3 * n + 1):
            s = translation(n, h, seam)
            check("seam inverse", mul(s, transpose(s)) == unit(n))
            check("kernel shift", mul(k, s) == mul(s, k))
            for i in range(n):
                for j in range(n):
                    check("periodization", k[i][j] == sum(
                        v * (seam if ((i + z) // n) % 2 else 1)
                        for z, v in kernel.items() if (i + z) % n == j))
                check("kernel norm", sum(map(abs, k[i])) <= sum(map(abs, kernel.values())))
            sy = mul(s, y)
            a = sub(y, mul(sy, transpose(s)))
            check("two differences", a == add(sub(y, sy), mul(sy, sub(unit(n), transpose(s)))))
            yh = y
            for r in range(7):
                t = translation(n, h * 2**r, seam)
                later = mul(mul(t, yh), transpose(t))
                yh = scale(F(1, 2), add(yh, later))
                check("sliding average", all(yh[i][i] == F(sum(
                    ((i + h * j) % n + 1) ** 2 for j in range(2**(r+1))), 2**(r+1))
                    for i in range(n)))


def dyadic():
    for n in range(15):
        scales = tuple(F(1, 2**j) for j in range(n + 1))
        t = scales[-1]
        spans = tuple(sorted(set((1, 2, 3, 5, 8, 13, 43, 99, 1249, 2**n, 3*2**n))))
        for h in spans:
            s = sum(min(1, h * u)**2 / u for u in scales)
            check("squared difference sum", s <= 4 * h)
            check("one difference", sum(min(1, h * u) / u for u in scales)**2 <= 8*h/t)
            for k in spans:
                a = sum(min(1, h*u) * min(1, k*u) / u for u in scales)
                check("two difference sum", a*a <= 16*h*k)
                for u in scales:
                    check("half order", min(1, h*u)**2 <= h*u)


def trial():
    base = ((1, 2, 1), (2, 0, -2), (1, -2, -1))
    spin = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    cols = ((1, 2), (3, 5), (1, -7), (0, 5), (1, -3), (5, 3))
    for sign, d, j in product((-1, 1), (1, 2, 4, 7), (0, 1, 3)):
        t = F(sign, d)
        # The last coordinate lies in the physical kernel.
        a = ((j, 1, 0), (1, 2, 0), (0, 0, 0))
        b = scale(F(1, 10*d), ((0, 1, 1), (0, 1, 0), (2, 0, -1)))
        e = sub(sub(a, base), b)
        l = inverse(real_form(base, t))
        full = inverse(real_form(a, t))
        b, e = real_form(b), real_form(e)
        z = real_form(spin)
        check("noncommuting spin control", mul(l, z) != mul(z, l))
        v = mul(inverse(add(unit(6), mul(l, b))), scale(abs(t), mul(l, cols)))
        check("ordered trial", v == scale(abs(t), mul(inverse(add(real_form(base, t), b)), cols)))
        check("defect", mul(real_form(a, t), v) == add(scale(abs(t), cols), mul(e, v)))
        err = sub(v, scale(abs(t), mul(full, cols)))
        check("residual propagation", err == mul(full, mul(e, v)))
        check("inverse bound", t*t*norm2(err) <= norm2(mul(e, v)))
        check("kernel equality", t*t*norm2((full[2], full[5])) == 2)
        check("sign swap", transpose(full) == inverse(real_form(a, -t)))
        rot = ((F(3, 5), F(-4, 5), 0, 0), (F(4, 5), F(3, 5), 0, 0), (0, 0, 0, 1))
        ext = mul(mul(transpose(rot), a), rot)
        f = tuple(u+(0,)*4 for u in rot) + tuple((0,)*4+u for u in rot)
        check("exact lift", mul(inverse(real_form(ext, t)), transpose(f)) ==
              mul(transpose(f), full))


if __name__ == "__main__":
    periodic_kernels()
    dyadic()
    trial()
    print(dict(sorted(counts.items())))
    print("PASS", sum(counts.values()), "exact assertions")
