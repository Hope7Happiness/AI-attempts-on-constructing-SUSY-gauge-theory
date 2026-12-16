"""Exact quaternionic fixtures for minors.md. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


def scale(c, a):
    return tuple(c*x for x in a)


def adj(a):
    return (a[0], -a[1], -a[2], -a[3])


def multiply(u, v):
    a, b, c, d = u
    x, y, z, t = v
    return (a*x-b*y-c*z-d*t, a*y+b*x+c*t-d*z,
            a*z-b*t+c*x+d*y, a*t+b*z-c*y+d*x)


def norm2(v):
    return sum(x*x for x in v)


def total(*vectors):
    return tuple(map(sum, zip(*vectors)))


def cdet(rows):
    # Gaussian integer Bareiss elimination on the full complex matrix.
    a = []
    for row in rows:
        upper, lower = [], []
        for x, y, z, w in row:
            upper.extend(((x, y), (z, w)))
            lower.extend(((-z, w), (x, -y)))
        a.extend((upper, lower))
    n = len(a)
    if not n:
        return 1
    sign, last = 1, (1, 0)
    for i in range(n-1):
        p = next((j for j in range(i, n) if a[j][i] != (0, 0)), None)
        if p is None:
            return 0
        if p != i:
            a[p], a[i] = a[i], a[p]
            sign = -sign
        x, y = a[i][i]
        h, k = last
        den = h*h+k*k
        for u in range(i+1, n):
            s, t = a[u][i]
            for v in range(i+1, n):
                r, q = a[u][v]
                b, c = a[i][v]
                re, im = x*r-y*q-s*b+t*c, y*r+x*q-t*b-s*c
                e, f = re*h+im*k, im*h-re*k
                assert e % den == f % den == 0
                a[u][v] = e//den, f//den
        last = a[i][i]
    x, y = a[-1][-1]
    assert y == 0 and sign*x >= 0
    return sign*x


def interpolate(values):
    """Ordinary coefficients via forward differences at integer nodes."""
    poly, basis = [F(0)]*len(values), [1]
    for j in range(len(values)):
        for i, x in enumerate(basis):
            poly[i] += F(x*values[0], factorial(j))
        values = [y-x for x, y in zip(values, values[1:])]
        basis = [x-j*y for x, y in zip([0]+basis, basis+[0])]
    return poly


counts = Counter()
zero = (0, 0, 0, 0)
unit = [tuple(int(i == j) for i in range(4)) for j in range(4)]
axis = range(4)
base = [[(-1)**((i & j).bit_count()) for j in axis] for i in axis]
# Unnormalized kernel columns. Each contributes a factor four.
left = [[scale(base[i][j], unit[i]) for j in axis] for i in axis]
right = [[scale(base[i][j], unit[(i+1) % 4]) for j in axis] for i in axis]
sites = (0, 2, 5, 7), (1, 3, 4, 7)


def mat(f):
    return [[f(i, j) for j in axis] for i in axis]


def matrix_sum(*blocks):
    return mat(lambda i, j: total(zero, *(a[i][j] for a in blocks)))


def weight(x, y, sep):
    if sep and x == y:
        return F(0)
    return F(max(1, min(abs(x-y), 16-abs(x-y))), 8)**3


def tree(I, J, sep):
    z = [sites[0][i] for i in I] + [sites[1][j] for j in J]
    used, result = {0}, F(1)
    while len(used) < len(z):
        c, v = min((weight(z[i], z[j], sep), j)
                   for i in used for j in range(len(z)) if j not in used)
        result *= c
        used.add(v)
    return result


def weighted(g, sep):
    return sum(norm2(g[i][j])*weight(sites[0][i], sites[1][j], sep)
               for i, j in product(axis, repeat=2))


def elementary(values, r):
    return sum(prod(z) for z in combinations(values, r))


def fixture(hp, hm):
    h = hp+hm
    coeff = [2**18, 7, 3, 1][:4-max(hp, hm)]
    spectrum = [16*c*c for c in coeff]
    pieces = [mat(lambda i, j: scale(c, multiply(multiply(left[i][hp+l], unit[l]),
                                             adj(right[j][hm+l]))))
              for l, c in enumerate(coeff)]
    g = matrix_sum(*pieces)
    offset = mat(lambda i, j: total(zero,
        *(multiply(left[i][l], unit[(j+l) % 4]) for l in range(hp)),
        *(multiply(unit[(i+l+1) % 4], adj(right[j][l])) for l in range(hm))))

    def minor(a, I, J):
        rows = [[a[i][j] for j in J]+left[i][:hp] for i in I]
        rows += [[scale(-1, adj(right[j][l])) for j in J]+[zero]*hp
                 for l in range(hm)]
        return cdet(rows)

    tau = {}
    for m in range(len(coeff)+1):
        mass, raw = 0, [F(0), F(0)]
        for I, J in product(combinations(axis, hp+m), combinations(axis, hm+m)):
            value = minor(g, I, J)
            assert value == minor(matrix_sum(g, offset), I, J)
            counts["kernel shifts"] += 1
            mass += value
            for sep in (0, 1):
                raw[sep] += tree(I, J, sep)*value
            for j in range(m):
                # The rank-j term also carries both arbitrary kernel shifts.
                a = matrix_sum(offset, *pieces[:j])
                samples = []
                for t in range(2*m+1):
                    b = mat(lambda r, c: total(a[r][c], scale(t, g[r][c])))
                    samples.append(minor(b, I, J))
                poly = interpolate(samples)
                assert not any(poly[:2*(m-j)]) and poly[2*m] == value
                assert sum(poly) == samples[1]
                counts["rank Taylor polynomials"] += 1
        assert mass == 4**h*elementary(spectrum, m)
        counts["full sums"] += 1
        for sep in (0, 1):
            if m == 0:
                tau[sep] = raw[sep]
            # Singular truncation is one allowed sequence in (1).
            errors = [weighted(matrix_sum(*pieces[j:]), sep) for j in range(m)]
            assert prod(errors) <= factorial(m)*elementary(spectrum, m)
            # Ordered normalization. The kernel factor 4**h cancels.
            match = comb(hp+m, m)*comb(hm+m, m)*factorial(m)
            constant = match**2 * 2**(3*m) * (2*m)**(2*m)
            lhs = raw[sep]*factorial(hp+m)*factorial(hm+m)
            assert lhs <= constant*tau[sep]*factorial(hp)*factorial(hm)*prod(errors)
            counts["weighted sectors"] += 1


def tails():
    for n in range(1, 8):
        for a in product((0, 1, 5, 10**10), repeat=n):
            if tuple(sorted(a, reverse=True)) != a:
                continue
            for m in range(1, n+1):
                assert prod(sum(a[j:]) for j in range(m)) <= factorial(m)*elementary(a, m)
                counts["distinct spectral sums"] += 1
    for n in range(3, 18):
        for d in range(1, n+1):
            # N=2**n, cutoff=2**(-d). These fixtures test the
            # summation exponents, independently of the thermal grid.
            z = 2**(n-d)
            cost = F(1, 2**(4*n))+sum(F(1, 2**(4*j))*min(1, F(2**j, z)**6)
                                        for j in range(n))
            assert cost*z**4 <= 3
            assert F(1, z**2)*F(1, z**6)**3 == F(1, z**5)**4
            counts["band powers"] += 1
    assert 5*F(441, 1100) == 1+F(221, 220)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    assert multiply(unit[1], unit[2]) == scale(-1, multiply(unit[2], unit[1]))
    for hp, hm in product(range(5), repeat=2):
        if (hp+hm) % 2 == 0:
            fixture(hp, hm)
    tails()
    print(dict(counts))
