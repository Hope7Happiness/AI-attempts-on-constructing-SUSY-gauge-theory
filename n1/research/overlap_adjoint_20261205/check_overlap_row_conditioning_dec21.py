"""Rational tests of overlap_row_conditioning_dec21."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path
from runpy import run_path

ops = run_path(str(Path(__file__).with_name("check_overlap_row_resolvent_dec21.py")))
tr, mul, inverse, add, sub, scale, unit = (
    ops[k] for k in ("transpose", "mul", "inverse", "add", "sub", "scale", "unit"))
hits = Counter()


def check(key, truth):
    if not truth:
        raise ArithmeticError(key)
    hits[key] += 1


def det(a):
    if not a:
        return 1
    return sum((-1)**j * x * det(tuple(r[:j]+r[j+1:] for r in a[1:]))
               for j, x in enumerate(a[0]) if x)


def proj(w):
    return mul(mul(w, inverse(mul(tr(w), w))), tr(w))


def status(p, i, take):
    e = tuple((int(j == i),) for j in range(len(p)))
    v = mul(p, e) if take else mul(sub(unit(len(p)), p), e)
    assert v[i][0] > 0
    return add(p, scale(1 if take else -1,
                        sub(mul(e, tr(e)), scale(1/v[i][0], mul(v, tr(v))))))


def moments(weights):
    z = sum(weights.values())
    avg = sum(j*x for j, x in weights.items()) / z
    return avg, sum((j-avg)**2*x for j, x in weights.items()) / z


def subsets():
    # Quaternionic planes over the real subalgebra, one index per line.
    for k in (1, 3, 5):
        for variant, m in product((0, 1), (F(1), F(1, 3), F(2, 5))):
            rows = tuple(tuple((int(i == j) if i < k else
                                ((i+1)*(j+3)+i**2+2*j**2) % 7-3)
                               for j in range(k)) for i in range(6))
            if variant:
                rows = rows[:k] + tuple(tuple((i+j) % 2 if j else 0
                                              for j in range(k)) for i in range(k, 6))
            w = tuple(tuple((m if i >= 3 else F(1))*x for x in r)
                      for i, r in enumerate(rows))
            p = proj(w)
            stats = {}
            mass = Counter()
            for s in combinations(range(6), k):
                h = sum(i >= 3 for i in s)
                j = h + (3-k)//2
                mismatch = set(range(3)) ^ set(s)
                check("index shift", j >= 0 and len(mismatch) == 2*j)
                weight = det(tuple(w[i] for i in s))**2
                check("tilt", weight * m**(3-k) ==
                      det(tuple(rows[i] for i in s))**2 * m**(2*j))
                mass[j] += weight
                stats[s] = (j, weight)
            check("Cauchy Binet", sum(mass.values()) == det(mul(tr(w), w)))
            base, var = moments(mass)
            for ell in range(1, 4):
                for inds in combinations(range(6), ell):
                    for values in product((0, 1), repeat=ell):
                        selected = {s: pair for s, pair in stats.items()
                                    if all((i in s) == val for i, val in zip(inds, values))}
                        q = p
                        for i, val in zip(inds, values):
                            if q[i][i] == 1-val:
                                q = None
                                break
                            q = status(q, i, val)
                        norm = sum(x for j, x in selected.values())
                        check("support", (q is None) == (norm == 0))
                        if not norm:
                            continue
                        check("projection", q == tr(q) == mul(q, q))
                        law = Counter()
                        for s, (j, x) in selected.items():
                            check("paired minor", det(tuple(tuple(q[i][l] for l in s)
                                                           for i in s)) == x/norm)
                            law[j] += x
                        mean, variance = moments(law)
                        check("mean rank", abs(mean-base) <= ell)
                        check("variance rank", 2*abs(variance-var) <= ell)
                        diag = sum(q[i][i] for i in range(3, 6))
                        check("mean trace", diag + (3-k)//2 == mean)
                        check("variance trace", diag-sum(q[i][j]**2 for i in range(3, 6)
                                                        for j in range(3, 6)) == variance)
                        for j, x in law.items():
                            if x:
                                check("Bayes", (x/mass[j])/(norm/sum(mass.values())) ==
                                      (x/norm)/(mass[j]/sum(mass.values())))


def log_bounds(x):
    # log x = twice the odd power series in y, with a rational tail.
    y = (x-1)/(x+1)
    est = 2*sum(y**j/j for j in range(1, 10, 2))
    err = 2*abs(y)**11/(11*(1-y*y))
    return est-err, est+err


def central():
    for den in (2, 3, 5, 11):
        for size in (36, 72, 126):
            n = size*den
            v = F(n*(den-1), den**2)
            def prob(t, k):
                return F(comb(t, k)*(den-1)**(t-k), den**t)
            mid = prob(n, size)
            check("central relative", (1-1/v)**2 <= 2*F(333, 106)*v*mid**2 and
                  2*F(355, 113)*v*mid**2 <= (1+1/v)**2)
            for ell in range(1, 10):
                for h in range(ell+1):
                    delta = h-F(ell, den)
                    ratio = prob(n-ell, size-h)/mid
                    price = (ell+1)/v+ell**3/v**2
                    lo, hi = log_bounds(ratio)
                    check("quadratic tilt", -price <= lo+delta**2/(2*v) <=
                          hi+delta**2/(2*v) <= price)
                    check("status probability", ratio ==
                          F(comb(n-ell, size-h)*den**ell, comb(n, size)*(den-1)**(ell-h)))
    # Deterministic zero slots shift the integer and leave the variance unchanged.
    mass = {i: F(comb(19, i)*2**i, 3**19) for i in range(20)}
    avg, var = moments(mass)
    for shift in range(-12, 13):
        check("forced shift", moments({i+shift: x for i, x in mass.items()}) ==
              (avg+shift, var))


if __name__ == "__main__":
    subsets()
    central()
    print(dict(sorted(hits.items())))
    print("PASS", sum(hits.values()), "exact assertions")
