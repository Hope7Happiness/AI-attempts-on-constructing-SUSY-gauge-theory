"""Finite rational checks for overlap_path_tilt_dec20. No gauge quadrature."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial as fac, prod
from pathlib import Path
from runpy import run_path

ref = run_path(str(Path(__file__).with_name("check_overlap_reflected_pressure_dec16.py")))
mul, inv, quat, one = (ref[k] for k in ("mul", "inv", "quat", "ONE"))
counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def path(x, word):
    p = one
    for i in word:
        q = x[abs(i)-1]
        p = mul(p, q if i > 0 else inv(q))
    return p


def chaos():
    paths = ((1, 2, -3), (1, -4, 5), (6, -7, 5), (6, -7, 5))
    weights = [F(t, 13) for t in (1, 3, 4, 5)]
    sets = [set(map(abs, w)) for w in paths]
    h = sum(sum(t for s, t in zip(sets, weights) if e in s)**2 for e in range(1, 8))
    basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    for seed, b in product(range(2), (4, 11)):
        x = [quat(seed+i) for i in range(7)]
        co = defaultdict(lambda: [F(0)]*4)
        for w, weight in zip(paths, weights):
            for r in range(4):
                for s in combinations(sorted(map(abs, w)), r):
                    for js in product(range(4), repeat=r):
                        y = x.copy()
                        for e, j in zip(s, js):
                            y[e-1] = basis[j]
                        q = path(y, w)
                        for k in range(4):
                            co[s, js][k] += weight*q[k]/b**r
        step = [tuple(F(1+e-j, 7) for j in range(4)) for e in range(1, 8)]
        y = [tuple(u+v/b for u, v in zip(q, dq)) for q, dq in zip(x, step)]
        for k in range(4):
            direct = sum(t*path(y, w)[k] for t, w in zip(weights, paths))
            series = sum(v[k]*prod(step[e-1][j] for e, j in zip(s, js))
                         for (s, js), v in co.items())
            check("ordered", direct == series)
            for r in range(1, 4):
                moment = sum(v[k]**2 for (s, _), v in co.items() if len(s) == r)
                pairs = sum(t*u*comb(len(s & l), r) for s, t in zip(sets, weights)
                            for l, u in zip(sets, weights))
                check("chaos", moment <= F(4, b*b)**r*pairs)
                check("meeting", pairs <= h*3**(r-1)/fac(r))
                check("mean", r != 1 or pairs == h)
    for r, j in product(range(1, 16), range(1, 19)):
        check("symmetric", fac(j*r) <= fac(r)**j*j**(j*r))


def moment(x, y, i, j, b):
    # Apply (y + derivative in x / b^2)^i to x^j after removing the kernel.
    f = {j: F(1)}
    for _ in range(i):
        q = defaultdict(F)
        for k, v in f.items():
            q[k] += y*v
            if k:
                q[k-1] += k*v/(b*b)
        f = q
    return sum(v*x**k for k, v in f.items())


def features():
    for x, y, b in product((F(-3, 5), F(0), F(5, 13)), (F(1), F(-7, 25)), (3, 17)):
        table = {}
        for i, j in product(range(9), repeat=2):
            v = moment(x, y, i, j, b)
            direct = sum(comb(i, r)*comb(j, r)*fac(r)*x**(j-r)*y**(i-r)/b**(2*r)
                         for r in range(min(i, j)+1))
            check("kernel", v == direct)
            table[i, j] = v
        for t in (F(-1), F(2)):
            p = [t**j/fac(j) for j in range(9)]

            def shifted(z, r):
                return sum(p[i]*comb(i, r)*z**(i-r) for i in range(r, 9))

            check("one_end", sum(table[0, j]*p[j] for j in range(9)) == shifted(x, 0))
            v = sum(table[i, j]*p[i]*p[j] for i, j in table)
            w = sum(fac(r)*shifted(x, r)*shifted(y, r)/b**(2*r) for r in range(9))
            check("two_ends", v == w)
            a = [sum(fac(r)*shifted(z, r)**2/b**(2*r) for r in range(9))
                 for z in (x, y)]
            check("cauchy", v*v <= prod(a))


def cyclic():
    # Two noncommuting, real rank-one densities with nonnegative cyclic trace.
    states = ((1, 2), (2, 1))
    gram = ((F(1), F(3, 5)), (F(3, 5), F(1)))
    for n in (4, 6, 8):
        for seq in product(range(2), repeat=n):
            pairs = tuple(zip(seq, seq[1:]+seq[:1]))
            tr = prod(sum(a*b for a, b in zip(states[i], states[j])) for i, j in pairs)
            base = prod(gram[i][j] for i, j in pairs)
            v = prod(gram[i][j]*F(8-5*(i-j)**2, 5) for i, j in pairs)
            check("trace", 0 <= abs(v*tr) <= F(8, 5)**n*base*tr)
            p = (F(3, 4), F(7, 5))
            for a, b in combinations(range(n), 2):
                check("ends", prod(p[i]/p[j] for i, j in pairs[a:b]) == p[seq[a]]/p[seq[b]])


if __name__ == "__main__":
    chaos()
    features()
    cyclic()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
