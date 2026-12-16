"""Finite exact tests for min_distance.md. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


def rectangle():
    # A Householder submatrix is a contraction. Remove r row directions
    # with a possibly unbounded perturbation factoring through r columns.
    rnd = Random(3051612)
    cases = saturations = 0
    for n in (6, 9, 13):
        for _ in range(6):
            a = [rnd.randrange(-7, 8) for i in range(n)]
            norm = sum(t*t for t in a)
            p, q = n-3, n-1
            b = [[(i == j) - F(2*a[i]*a[j], norm) for j in range(q)]
                 for i in range(p)]
            before = sum(t*t for row in b for t in row)
            for r in range(1, p):
                u = [[rnd.randrange(-3, 4) for _ in range(r)] for i in range(p)]
                v = [[rnd.randrange(-3, 4) for j in range(q)] for _ in range(r)]
                for factor in (F(-1, 1000), 2**40, None):
                    if factor is None:
                        # Purposely cancel the first r rows.
                        corrected = [row if i >= r else [F(0)]*q
                                     for i, row in enumerate(b)]
                    else:
                        corrected = [[b[i][j] + factor*sum(u[i][t]*v[t][j]
                                      for t in range(r)) for j in range(q)]
                                     for i in range(p)]
                    assert sum(t*t for row in corrected for t in row) >= before-r
                    cases += 1
        for r in range(1, p):
            # The identity with its last input columns zeroed outside p
            # has p unit singular values. Cancelling r saturates the bound.
            after = sum((int(i == j) - int(i == j and i < r))**2
                        for i in range(p) for j in range(q))
            assert after == p-r
            saturations += 1
    return cases, saturations


def masks():
    # Test the displacement box exactly, including exclusion at both ends.
    n = 32*3**3
    checked = 0
    for radius in (16, 17, 19, 23, 27, 31, 32, 33):
        width, pitch = radius//16, 16*radius
        axis = [pitch*j+i for j in range(n//pitch) for i in range(width)]
        offsets = range(radius, (3*radius)//2+1)
        old = (n-1, (axis[-1]+radius) % n)
        dist = lambda x, y: min(abs(x-y), n-abs(x-y))**2
        # All four coordinates have the same available starts, and
        # both old points are of the form (x,x,x,x).
        for x, h in product(axis, offsets):
            y = (x+h) % n
            assert 4*min(dist(y, a) for a in axis) >= radius**2
            assert dist(x, y) == h*h
        # The diagonal old points make the exclusion count factor by axis.
        # Group configurations with identical squared distances to the
        # two old points, then sum over four coordinates.
        one = Counter(tuple(dist(x, a) for a in old) +
                      tuple(dist((x+h) % n, a) for a in old)
                      for x, h in product(axis, offsets))
        bound = radius**2 + 1
        counts = {(0, 0, 0, 0): 1}
        for _ in range(4):
            updated = Counter()
            for a, b in product(counts, one):
                c = tuple(min(i+j, bound) for i, j in zip(a, b))
                updated[c] += counts[a]*one[b]
            counts = updated
        total = (len(axis)*len(offsets))**4
        assert sum(counts.values()) == total
        lost_start = sum(v for d, v in counts.items() if min(d[:2]) < bound)
        lost_end = sum(v for d, v in counts.items() if min(d[2:]) < bound)
        survived = counts.get((bound,)*4, 0)
        assert lost_start and lost_end
        if n >= 2*pitch:
            assert survived > 0
        assert survived >= total - lost_start - lost_end
        assert survived >= total - 2*len(old)*(2*radius+1)**4*len(offsets)**4
        checked += total
    return checked


def growth():
    checks = 0
    for i in range(11, 16):
        n = 32*3**i
        for r in (16, 17, 31, 32, 48, 64, 95, 127, 257):
            starts = ((n//(16*r))*(r//16))**4
            assert starts*1024**4 >= n**4
            for k in (2, 4, 10, 228, 512):
                remaining = starts-2*(k-2)*(2*r+1)**4
                assert 2*remaining >= starts
                assert remaining*(r//2+1)**4*32*1024**4 >= n**4*r**4
                assert F(2, n//32+1)**2 * n**4 >= n**2
                # A geometric shell [r/N, 2r/N] with the upper
                # tail at 2r gives a constant endpoint contribution.
                assert (F(2*r, n)**k-F(r, n)**k)*F(n, 2*r)**k == 1-F(1, 2)**k
                checks += 1
    return checks


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    print('Rectangular losses and saturations', *rectangle())
    print('Four-dimensional ordered pairs', masks())
    print('Density and endpoint checks', growth())
