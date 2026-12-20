"""Exact quaternion differentiation and flat covariance checks."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
from sympy import Matrix, eye, zeros

flux = run_path(str(Path(__file__).with_name("check_wilson_ward_flux_dec20.py")))
mul, bar, rot, one, basis, link, plus = (
    flux[k] for k in ("mul", "bar", "rot", "one", "basis", "link", "plus"))
checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


def imag(v):
    return (0, *v[1:])


def neg(v):
    return tuple(-x for x in v)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def ordered(word):
    q = one
    for w in word:
        q = mul(q, w)
    return q


def plaquettes():
    noncommuting = 0
    for n, x, (i, j) in product((3, 4, 5), product((0, 2), repeat=4),
                               combinations(range(4), 2)):
        a, b = link(x, i), link(plus(x, i, n), j)
        c, d = link(plus(x, j, n), i), link(x, j)
        word = [a, b, bar(c), bar(d)]
        f = ordered(word)
        for k in range(4):
            s = 1 if k < 2 else -1
            p = ordered(word[:k+(s == -1)])
            for u in basis:
                du = mul(u, word[k]) if s == 1 else neg(mul(word[k], u))
                df = ordered(word[:k]+[du]+word[k+1:])
                h = rot((one, a, d, one)[k], u)
                v = h if s == 1 else neg(rot(f, h))
                check(mul(df, bar(f)) == v)
                check(-df[0] == s*dot(h, imag(f)))
                check(df == (mul(rot(p, u), f) if s == 1
                             else neg(mul(rot(p, u), f))))
                noncommuting += s == -1 and mul(df, bar(f)) != neg(h)
            q = link(x, (i+j+k) % 4)
            y = mul(q, p)
            check(sum(dot(u, rot(q, rot(p, u))) for u in basis)
                  == 3-4*dot(imag(y), imag(y)))
            t = sum(dot(u, rot(q, imag(mul(rot(p, u), f)))) for u in basis)
            check((t-3+4*dot(imag(y), imag(y)))**2 <= 18*(1-f[0]))
    check(noncommuting > 0)


def flat():
    # Pull back the 4-torus incidence to commuting cyclic translations,
    # keeping the harmonic mode. Projection is exact over the rationals.
    for n in range(3, 9):
        s = zeros(n)
        for i in range(n):
            s[i, (i+1) % n] = 1
        h = [s**(1+2*j)-eye(n) for j in range(4)]
        d = zeros(6*n, 4*n)
        for k, (i, j) in enumerate(combinations(range(4), 2)):
            d[k*n:k*n+n, j*n:j*n+n] = h[i]
            d[k*n:k*n+n, i*n:i*n+n] = -h[j]
        q = Matrix.hstack(*d.columnspace())
        proj = q*(q.T*q).inv()*q.T
        check(proj.trace() == q.cols == 3*(n-1))
        check(proj**2 == proj and proj.T == proj)
        p = eye(n)-sum((x.T*x for x in h), zeros(n))/16
        k = sum((p**i for i in range(6)), zeros(n))/16
        m = d*d.T*Matrix.diag(*([k]*6))
        remainder = Matrix.diag(*([p**6]*6))
        check(m == proj*(eye(6*n)-remainder))
        alt = d*(d.T*Matrix.diag(*([k]*6)))
        for i, j, v in product(range(6), range(6), range(n)):
            def trace_after_shift(matrix):
                return sum(matrix[j*n+(l+v) % n, i*n+l] for l in range(n))
            check(abs(trace_after_shift(m)-trace_after_shift(proj)) <= remainder.trace())
            check(trace_after_shift(m) == trace_after_shift(alt))


def rates():
    r, d, t, delta = F(13, 100), F(51, 200), F(53, 100), F(51, 200)
    check(max(r+2*r, r+d) < t)
    check(r-F(1, 2) < -delta and r-1+4*r == -F(35, 100))
    check(-4*r < -F(35, 100))
    check(t+delta == F(157, 200) < 2*t-2*r == F(4, 5))
    check(2*r > delta and d < 2*r)
    check(2*r < F(1, 2))


if __name__ == "__main__":
    plaquettes()
    flat()
    rates()
    print(f"PASS Wilson face covariance: {checks} exact checks")
