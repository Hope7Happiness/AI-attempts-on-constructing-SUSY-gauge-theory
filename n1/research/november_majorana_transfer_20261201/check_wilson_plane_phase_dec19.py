"""Exact arithmetic checks for the exceptional-sector phase argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

from sympy import I, Matrix, diag, eye, expand, im, kronecker_product, symbols

counts = Counter()


def check(key, test):
    if not test:
        raise AssertionError(key)
    counts[key] += 1


def pf(a):
    if a.rows == 0:
        return 1
    return expand(sum((-1)**(j+1)*a[0, j]*pf(a.extract(
        [i for i in range(a.rows) if i not in (0, j)],
        [i for i in range(a.rows) if i not in (0, j)])) for j in range(1, a.cols)))


def rank_trace():
    # Quaternion-compatible skew pairs with a coupled color projection.
    s = Matrix([[0, 1], [-1, 0]])
    j = kronecker_product(eye(3), s)
    chir = diag(1, -1, 1)
    charge = kronecker_product(chir, s)
    t = symbols("t", real=True)
    covered = [0, 0, 0]
    for d, e in product((-2, -1, 0, 1, 2), (-1, 0, 1)):
        h = Matrix([[d, e, 0], [e, 1, 1], [0, 1, 2]])
        w = Matrix([1, e, 0])
        q = w*w.T/(w.T*w)[0]
        check("projection", q*q == q and q.T == q)
        m = h+I*q
        mr = kronecker_product(m, eye(2))
        a = -j*mr
        check("skew", a.T == -a)
        check("divisor", pf(charge)**2 == 1)
        check("pair determinant", pf(a) == -m.det().expand())
        check("square", (pf(a)**2-mr.det()).expand() == 0)
        orig = h.det()
        covered[2 if orig > 0 else 0 if orig < 0 else 1] += 1
        # An explicit projection exponential: all terms of order two vanish.
        pol = pf(-j*kronecker_product(h+I*t*q, eye(2)))
        check("exterior rank", pol.diff(t, 2) == 0)
        check("restoration", (pol.subs(t, 1)-pol.diff(t)+orig).expand() == 0)
        if m.det() == 0:
            continue
        g = m.inv().applyfunc(expand)
        loss = (g.conjugate().T*q*g).applyfunc(expand)
        check("imaginary resolvent", ((g-g.conjugate().T)/(2*I)+loss).applyfunc(expand)
              == eye(3)*0)
        check("rank remains", loss.rank() == 1)
        check("trace sign", im((g*chir).trace()) == -(loss*chir).trace().expand())
        p = pf(-j*kronecker_product(m+t*chir, eye(2)))
        check("Pf derivative", (p.diff(t).subs(t, 0)-
              pf(a)*(g*chir).trace()).expand() == 0)
        check("phase half", im((p.diff(t)/p).subs(t, 0).expand()) ==
              im((mr.inv()*kronecker_product(chir, eye(2))).trace()/2))
    check("all three orientations", min(covered) > 0)


def chebyshev(n, x):
    a, b = F(1), x
    for _ in range(n):
        a, b = b, 2*x*b-a
    return a


def inverse_series():
    for c in range(2, 12):
        a, l = F(1, c), F(2)
        center = (l*l+a*a)/(l*l-a*a)
        ratio = (l+a)/(l-a)
        for j in range(1, 20):
            norm = chebyshev(j, center)
            check("denominator", norm == (ratio**j+ratio**(-j))/2)
            for k in range(13):
                for sign in (-1, 1):
                    x = sign*(a+(l-a)*F(k, 12))
                    z = (l*l+a*a-2*x*x)/(l*l-a*a)
                    approx = (1-chebyshev(j, z)/norm)/x
                    check("inverse error", abs(approx-1/x) <= 2*ratio**(-j)/a)
                    check("oddness", approx == -(1-chebyshev(j, z)/norm)/(-x))


def compositions():
    for degree in range(1, 41):
        for p in range(1, degree+1):
            check("total index", sum(comb(d-1, p-1) for d in range(p, degree+1))
                  == comb(degree, p) <= 2**degree)
    for h, ell in product(range(1, 9), range(1, 10)):
        k = 8*h*ell
        check("Taylor cutoff", 4*(h*ell)**(k+1) <= factorial(k+1))
        for p in range(k+1):
            check("factorial", h**p <= 3**h*factorial(p))


def spectral_and_grid():
    for n in range(1, 7):
        for gaps in product((0, 1, 3), repeat=n):
            ordered = sorted(gaps, reverse=True)
            for r in range(n+1):
                repaired = [max(1, k) for k in ordered[r:]]+[1]*r
                upper = lower = F(1)
                for a, b in zip(ordered, repaired):
                    upper *= max(F(1, 2), a)
                    lower *= b
                check("rank clip", upper <= 3**r*lower)
    for i in range(1, 81):
        b = F(i, 80)
        for j in range(1, i+1):
            u = F(j, 80)
            check("gap", (1-b/2)**2-1+(b+b/2+u)/10 <= -b/2)
            check("phase gap", 1-(b+u)/10-(1-b)**2 >= 4*b/5)
    for cells in range(1, 10):
        z = F(1, 16)
        check("sector sum", sum(comb(h+cells-1, h)*z**h for h in range(18))
              < (1-z)**(-cells) <= (1+2*z)**cells)


if __name__ == "__main__":
    rank_trace()
    inverse_series()
    compositions()
    spectral_and_grid()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")
