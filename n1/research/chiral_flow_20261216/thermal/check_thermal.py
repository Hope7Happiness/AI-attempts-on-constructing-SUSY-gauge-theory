"""Full free thermal half-overlap sums. Float64 diagnostics, no quadrature."""
from math import fsum, log, pi
import numpy as np


def spectrum_terms(b, s2, n):
    # v / (1-v) by rationalizing the smaller of the two numerators.
    h = np.sqrt(b*b + s2)
    r = np.where(b < 0, s2 / (h - b)**2, (h + b)**2 / s2)
    t = n*n * r
    return 1 / (t * (1 + t))


def sum_grid(n):
    # Reflect three integer axes and one shifted axis. Sort only the integer axes.
    assert n >= 4 and n % 2 == 0
    m = n // 2
    p = 2*pi/n * np.arange(m+1)
    pt = 2*pi/n * (np.arange(m)+0.5)
    c, s = 2*np.sin(p/2)**2, np.sin(p)**2
    ct, st = 2*np.sin(pt/2)**2, np.sin(pt)**2
    sign_count = np.full(m+1, 2, dtype=np.int64)
    sign_count[[0, m]] = 1
    sums, total = [], 0
    for k in range(m+1):
        i, j = np.triu_indices(k+1)
        perms = np.where(i == k, 1, np.where((i == j) | (j == k), 3, 6))
        mult = 2 * 3 * sign_count[i] * sign_count[j] * sign_count[k] * perms
        total += int(mult.sum()) * m
        for a in range(0, len(i), 2048):
            part = slice(a, a+2048)
            x, y, w = i[part], j[part], mult[part, None]
            b = (c[x] + c[y] + c[k] - 1)[:, None] + ct
            s2 = (s[x] + s[y] + s[k])[:, None] + st
            u = spectrum_terms(b, s2, n)
            assert np.all((u > 0) & np.isfinite(u))
            sums.append([float((w * f).sum()) for f in
                         (u, np.log1p(u/4), np.log1p(u/(2+log(n))**2))])
    assert total == 3*n**4
    return tuple(map(fsum, zip(*sums)))


def unsorted_grid(n):
    # Independent direct normalization from the ungrouped donor symbol.
    p = 2*pi/n * np.arange(n)
    grid = np.meshgrid(p, p, p, p + pi/n, indexing='ij')
    b = 3 - sum(np.cos(g) for g in grid)
    h = np.sqrt(b*b + sum(np.sin(g)**2 for g in grid))
    v = (1 + b/h)/2
    u = (1-v)**2 / (n**4 * v * (v+(1-v)/n**2))
    return tuple(3*float(x.sum()) for x in
                 (u, np.log1p(u/4), np.log1p(u/(2+log(n))**2)))


def main():
    for n in (4, 6, 8, 12, 16, 24, 32):
        np.testing.assert_allclose(sum_grid(n), unsorted_grid(n),
                                   rtol=2e-12, atol=2e-14)
    print("Seven independent full-grid comparisons passed.")
    print("N     sum(u)       finite part   log fixed    log running   step slope")
    previous = None
    for n in (32, 96, 288):
        s, fixed, running = sum_grid(n)
        assert 0 < fixed < s/4 and 0 < running < s/(2+log(n))**2
        slope = '-' if previous is None else f'{(s-previous)/log(3):.10f}'
        print(f'{n:3d}   {s:.10f}  {s-6*log(n)/pi**2:.10f}'
              f'  {fixed:.10f}  {running:.10f}  {slope}')
        previous = s


if __name__ == '__main__':
    main()
