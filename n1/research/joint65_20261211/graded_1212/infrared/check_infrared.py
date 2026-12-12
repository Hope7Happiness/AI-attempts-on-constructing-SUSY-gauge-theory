"""Finite exact identities for the infrared charge estimates. No gauge integral."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
from math import comb
import sympy as S

counts = {}


def check(group, result):
    if not result:
        raise AssertionError(group)
    counts[group] = counts.get(group, 0) + 1


def constants():
    check('locality', 8 * 128 < 4095)
    check('locality', F(511, 512) + (F(26, 128) + F(1, 16384)) / 256
          < F(1023, 1024))
    check('locality', F(1, 4096) - F(8, 65536) == F(1, 8192))
    for d in (1, 2, 65535, 65536, 65537, 10**7, 10**10):
        n = d // 65536
        for denom in range(1, 33):
            # For s=1/denom the two Archimedean bounds certify ceil(4*pi/s)
            # when both ceilings agree. Check the bound even if they differ.
            low = (4 * 333 * denom + 105) // 106
            high = (4 * 355 * denom + 112) // 113
            for k in range(low, high + 1):
                ell = (n + 1) // (k - 1)
                check('degree', ell * (k - 1) <= n + 1 < (ell + 1) * (k - 1))
                check('degree', (ell + 1) * (k - 1) * 65536 > d)
    for k in (1, 3, 13, 19):
        for ell in range(5):
            p = [F(1)]
            for _ in range(ell):
                c = [F(0)] * (len(p) + k - 1)
                for i, x in enumerate(p):
                    for j in range(k):
                        c[i + j] += x / k
                p = c
            check('filter', sum(p) == 1 and min(p) >= 0)
            for m in (F(0), F(2, 7), F(1)):
                rho = (1 - m) / (1 + m)
                prev = F(0)
                for j, x in enumerate(p):
                    coeff = (2 / (1 + m)) * sum(p[j + 1:]) * rho**j
                    check('filter', 0 <= coeff <= 2)
                    check('filter', ((1 + m) * coeff - (1 - m) * prev) / 2
                          == int(j == 0) - x * rho**j)
                    prev = coeff


def berezin():
    """Direct ordered-complement Berezin recursion on 24 coordinates.

    The active two spin blocks are coupled. Four more complete blocks
    have V=-1. The fixtures obey the unitary-circle and skew symmetries.
    They need not come from a physical link history.
    """
    c = S.Matrix([[0, -1, 0, 0], [1, 0, 0, 0],
                  [0, 0, 0, 1], [0, 0, -1, 0]])
    t = S.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
                  [-1, 0, 0, 0], [0, -1, 0, 0]])
    full_c = S.diag(*([c] * 6))
    mix = S.diag(S.kronecker_product(S.Matrix([[3, 4], [-4, 3]]) / 5, S.eye(4)),
                 S.eye(16))
    unit = S.eye(24)
    # Angle cutoff 1. cos(1) is strictly between 1/2 and 13/24.
    # Columns give cos, sin and the exact low-window flag.
    for x, y, inside in ((5, 0, 1), (3, 4, 1), (0, 5, 0), (-5, 0, 0)):
        v = mix * S.diag((x * S.eye(4) + y * t) / 5, -t, -S.eye(16)) * mix.T
        e = mix * S.diag(inside * S.eye(4), S.zeros(20)) * mix.T
        d = (unit - v) / 2
        check('24 matrix', v.T * v == unit and d.T * full_c == full_c * d)
        check('24 matrix', e * e == e and e * v == v * e)
        for m in (S.Integer(0), S.Rational(1, 3), S.Integer(1)):
            dm = m * unit + (1 - m) * d
            cd = full_c * dm
            check('24 matrix', cd == -cd.T)
            z = (1 - m) / (1 + m) * v
            power, average, poly = unit, S.zeros(24), S.zeros(24)
            for j in range(13):
                average += power / 13
                poly += 2 * (12 - j) / (13 * (1 + m)) * power
                power = power * z
            residual = e * average
            # Only the hard complement is inverted, including at m=0.
            g = poly + (unit - e) * average * (dm * (unit - e) + e).inv()
            check('24 matrix', dm * g == unit - residual == g * dm)
            check('24 matrix', (g * full_c.T).T == -g * full_c.T)

            @lru_cache(None)
            def pf(coords):
                if not coords:
                    return S.Integer(1)
                return sum((1 if j % 2 else -1) * cd[coords[0], coords[j]]
                           * pf(coords[1:j] + coords[j + 1:])
                           for j in range(1, len(coords)) if cd[coords[0], coords[j]])

            @lru_cache(None)
            def word(rows):
                if len(set(rows)) != len(rows):
                    return S.Integer(0)
                rest = tuple(i for i in range(24) if i not in rows)
                inversions = sum(i > j for i, j in combinations(rows + rest, 2))
                return (-1)**inversions * pf(rest)

            expected = ((5-x) + (5+x) * m**2) / 10 * (1 + m**2) / 2
            check('24 matrix', word(()) == expected)
            if not x - 5 and not m:
                check('saturation', word(()) == 0 and word((0, 1, 2, 3)) != 0)
                check('saturation', all(word(r) == 0 for r in combinations(range(24), 2)))
            contacts = -g * full_c.T
            for k in (1, 3, 5, 7):
                for rows in combinations(range(8), k):
                    # Left side is evaluated by the oriented complement.
                    vals = S.Matrix([word((i,) + rows) for i in range(8)])
                    lhs = (unit - residual)[:8, :8] * vals
                    rhs = S.zeros(8, 1)
                    for j, idx in enumerate(rows):
                        rhs += (-1)**j * contacts[:8, idx] * word(rows[:j] + rows[j+1:])
                    for i in range(8):
                        check('oriented contacts', lhs[i] == rhs[i])


def signed_norms():
    # Exact eigenbasis with both signs, null space and small nonzero block.
    # The soft output may have components in every block. This checks the
    # vector form that implies (10), with tau = epsilon.
    tau = F(1, 16)
    roots = [F(0), F(1, 8), F(1, 4), F(1, 2), F(1), F(8)]
    vals = [(-1)**i * x*x for i, x in enumerate(roots)]
    for j in range(100):
        v = [F((j + 3)**(i + 1) % 19 - 9) for i in range(6)]
        w = [x * a + tau * z for x, a, z in zip(vals, v, v[1:] + v[:1])]
        target = [(-1)**i * roots[i] * v[i] for i in range(6)]
        filtered = [b / r if r*r >= tau else 0 for b, r in zip(w, roots)]
        error2 = sum((a-b)**2 for a, b in zip(target, filtered))
        check('signed norm', error2 <= 4 * tau * sum(a*a for a in v))
        check('signed norm', sum((a*x-b)**2 for a,x,b in zip(v,vals,w))
              == tau**2 * sum(a*a for a in v))


def seam():
    for n in range(4, 82, 2):
        for sign in (-1, 1):
            for i in range(n):
                x = [int(t == i) for t in range(n)]
                y = [((t + 1)**3 + n) % 31 - 15 for t in range(n)]

                def diff(v, t):
                    up = v[t+1] if t+1 < n else sign * v[0]
                    down = v[t-1] if t else sign * v[-1]
                    return F(up-down, 2)

                check('seam', sum(x[t]*diff(y, t) + y[t]*diff(x, t)
                                  for t in range(n)) == 0)


if __name__ == '__main__':
    constants()
    berezin()
    signed_norms()
    seam()
    print(counts)
    print(sum(counts.values()), 'exact checks passed')
