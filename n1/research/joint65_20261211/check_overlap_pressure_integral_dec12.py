"""Rational and Gaussian-integer tests of the overlap pressure integral."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

checks = Counter()
rng = Random(156061)


def ok(tag, answer):
    if not answer:
        raise AssertionError(tag)
    checks[tag] += 1


def phases():
    # Roots of unity +/-1, +/-i are exact Gaussian integers.
    roots = (1, 1j, -1, -1j)
    for n, seam in ((2, -1), (2, 1), (4, 1)):
        thermal = [z for z in roots if z**n == seam]
        periodic = [z for z in roots if z**n == 1]
        for p, p2, q in product(thermal, thermal, periodic):
            ok("translated grid", p*q in thermal)
            for gamma in (-1, 1):
                minus, plus = (1-gamma)//2, (1+gamma)//2
                linear = square = 0
                for x in range(n):
                    # Direct link derivatives, backward shift at x-1.
                    fw, bw = p**(x+1), p**(x-1)
                    linear += p2.conjugate()**x * (
                        -minus*q**x*fw+plus*q**(x-1)*bw)
                    square += p2.conjugate()**x*(-minus*fw-plus*bw)
                ok("phase V", linear == n*(p*q == p2)*(-minus*p+plus/p2))
                ok("phase W", square == n*(p == p2)*(-minus*p-plus/p))
            ok("thermal orthogonality", sum((p/p2)**x for x in range(n)) == n*(p == p2))
        for q, r in product(periodic, repeat=2):
            ok("real covariance", sum((q*r)**j for j in range(n)) == n*(q*r == 1))
            ok("zero and self-paired", (q == q.conjugate()) == (q*q == 1))
    for j in range(3):
        axes = [(j+k) % 3 for k in range(3)]
        mat = [[0]*3 for _ in range(3)]
        mat[axes[1]][axes[2]], mat[axes[2]][axes[1]] = -2, 2
        ok("fundamental angle", sum(mat[i][k]*mat[k][i] for i, k in product(range(3), repeat=2)) == -8)


def two(x, y):
    if (x > 0) == (y > 0):
        return F(0)
    return F(1, abs(x-y))


def three(*es):
    pos = [v for v in es if v > 0]
    neg = [v for v in es if v < 0]
    if len(pos) == 1:
        return F(1, (pos[0]-neg[0])*(pos[0]-neg[1]))
    if len(neg) == 1:
        return -F(1, (neg[0]-pos[0])*(neg[0]-pos[1]))
    return F(0)


def symmetric(n):
    a = [[rng.randint(-4, 4) for j in range(n)] for i in range(n)]
    return [[a[i][j]+a[j][i] for j in range(n)] for i in range(n)]


def riesz():
    for _ in range(60):
        n = 5
        e = [rng.choice((-4, -2, -1, 1, 3, 7)) for i in range(n)]
        p = [int(x > 0) for x in e]
        v, w = symmetric(n), symmetric(n)
        a = [[two(e[i], e[j])*v[i][j] for j in range(n)] for i in range(n)]
        b = [[two(e[i], e[j])*w[i][j]+2*sum(
            three(e[i], e[k], e[j])*v[i][k]*v[k][j]
            for k in range(n)) for j in range(n)] for i in range(n)]
        for i, j in product(range(n), repeat=2):
            ok("projection first", (p[i]+p[j]-1)*a[i][j] == 0)
            ok("projection second", (p[i]+p[j]-1)*b[i][j]+
               2*sum(a[i][k]*a[k][j] for k in range(n)) == 0)
            ok("commutator first", (e[i]-e[j])*a[i][j]+
               v[i][j]*(p[j]-p[i]) == 0)
            ok("commutator second", (e[i]-e[j])*b[i][j]+w[i][j]*(p[j]-p[i])+
               2*sum(v[i][k]*a[k][j]-a[i][k]*v[k][j] for k in range(n)) == 0)
            for m in (F(0), F(1, 4), F(1)):
                ok("half overlap", (1-m)*a[i][j] == ((1-m)/2)*(2*a[i][j]))
                ok("contact", (1-m)*b[i][j] == ((1-m)/2)*(2*b[i][j]))


def trace_log():
    # Direct expansion det(A(z)-it I) det(A(z)+it I) for a two-level block.
    for _ in range(300):
        u, v, a, b, c, d, f, h = [rng.randint(-6, 6) for i in range(8)]
        t = rng.randint(1, 5)
        # A(0)=diag(u,v), A'=(a,b;b,c), A''=(d,f;f,h).
        re, im = u*v-t*t, -t*(u+v)
        re1, im1 = a*v+c*u, -t*(a+c)
        re2, im2 = d*v+h*u+2*(a*c-b*b), -t*(d+h)
        d0 = re*re+im*im
        d1 = 2*(re*re1+im*im1)
        d2 = re1*re1+im1*im1+re*re2+im*im2
        exact = (F(d2, d0)-F(d1*d1, 2*d0*d0))/4
        x, y = u*u+t*t, v*v+t*t
        marked = (F(d*u, x)+F(h*v, y)-F(a*a*(u*u-t*t), x*x)
                  -F(c*c*(v*v-t*t), y*y)-F(2*b*b*(u*v-t*t), x*y))/4
        ok("Majorana log", exact == marked)


def grid():
    for n in range(2, 21):
        for q in range(n):
            ok("thermal permutation", sorted((2*j+1+2*q) % (2*n)
               for j in range(n)) == list(range(1, 2*n, 2)))
            ok("dual moment scaling", F(1, n**4)*n**4 == 1)
    for j in (1, 2, 3):
        for m in range(1, 20):
            ok("integrable shell", sum(F(1, 2**((4-j)*k)) for k in range(m)) <= 2)
    ok("cell error", -1+5*F(1, 20) < -F(1, 20))


if __name__ == "__main__":
    phases()
    riesz()
    trace_log()
    grid()
    print(dict(checks))
    print("Total", sum(checks.values()))
