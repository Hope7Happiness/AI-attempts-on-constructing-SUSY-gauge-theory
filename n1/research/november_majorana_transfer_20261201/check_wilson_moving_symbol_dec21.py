"""Exact finite identities for wilson_moving_symbol_dec21.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

checks = Counter()


def verify(group, ok):
    if not ok:
        raise AssertionError((group, checks))
    checks[group] += 1


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c*a for a in x)


def mul(x, y):
    return tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2))
                 for i, j in product(range(2), repeat=2))


def powers(x, n):
    a = [(1, 0, 0, 1)]
    for _ in range(n):
        a.append(mul(a[-1], x))
    return a


def tagged_product():
    for a, b, c in product(range(1, 5), (-3, -1, 2, 4), range(1, 8)):
        A = (a+1, 1, 1, 3*a)
        L = (a-4, b, b, c)
        V = add(L, scale(-1, A))
        identity = (1, 0, 0, 1)
        # Multiply (3) by M^(2n). Either tag alone need not commute.
        M = 32
        tags = [(V[0], 0, 0, V[3]), (0, V[1], V[2], 0)]
        x = powers(add(scale(M, identity), scale(-1, L)), 18)
        y = powers(add(scale(M, identity), scale(-1, A)), 18)
        for k in range(2, 19, 2):
            total = (0,)*4
            for z in tags:
                term = mul(z, x[k])
                for i in range(k):
                    t = mul(A, mul(y[i], mul(z, x[k-1-i])))
                    term = add(term, scale(-1, t))
                total = add(total, term)
            verify("order", total == add(mul(L, x[k]), scale(-1, mul(A, y[k]))))
            verify("symmetry", total[1] == total[2])
            for l in (0, 1, 17, M):
                verify("formal", M**k-l*sum((M-l)**i*M**(k-1-i)
                                             for i in range(k)) == (M-l)**k)


def divergence():
    # Exact complex arithmetic in Gaussian integer pairs, d_mu = 1-exp(-i q_mu).
    def prod(z, w):
        return (z[0]*w[0]-z[1]*w[1], z[1]*w[0]+z[0]*w[1])

    def norm(v):
        return sum(a*a+b*b for a, b in v)

    def dot(d, v):
        return tuple(sum(prod(x, y)[i] for x, y in zip(d, v)) for i in range(2))

    for d in product(((0, 0), (1, -1), (2, 0), (1, 1)), repeat=4):
        q = norm(d)
        star = [(x, -y) for x, y in d]
        for i in range(1, 5):
            v = [(i*k-2, k-i) for k in range(4)]
            for _ in range(6):
                div = dot(d, v)
                long = [prod(c, div) for c in star]
                nxt = [add(scale(16-q, x), y) for x, y in zip(v, long)]
                verify("divergence", dot(d, nxt) == scale(16, div))
                verify("transverse", q*norm(nxt)-256*norm([div]) ==
                       (16-q)**2*(q*norm(v)-norm([div])))
                verify("norm", norm(nxt) <= 256*norm(v))
                v = nxt

    # Fourier orthogonality for the retained interval via Laurent coefficients.
    for m in range(1, 65):
        c = Counter(i-j for i in range(m) for j in range(m))
        verify("box", F(c[0], m*m) == F(1, m))
        verify("box", sum(c.values()) == m*m)


def restriction():
    # Every nonzero summand of a power using a tagged rough site has
    # an endpoint in the deleted band. Restoring the original form only
    # needs a two-step enlargement, independent of the polynomial degree.
    for n in range(1, 7):
        r = 2*(2*n+1)
        for k in range(2*n+2):
            for a in range(k+1):
                verify("supports", 2*a <= r and 2*(k-a) <= r)
                verify("supports", sum(comb(k, j) for j in range(a+1)) <= 2**k)
        for x, step in product(range(-2*r, 2*r+1), range(-2, 3)):
            y = x+step
            for u, v in product((-5, 0, 1), (-2, 0, 3)):
                term = u*v*(1-int(abs(x)>r and abs(y)>r))
                verify("band", 2*abs(term) <= u*u*int(abs(x)<=r+2)
                       + v*v*int(abs(y)<=r+2))
    for i, v in product(range(-60, 65), (1, 3, 11, 28)):
        verify("minorant", i*(1-F(i, 64))**(2*v) <= i)


def exponents():
    # All figures use powers of 1/epsilon, before beta is selected.
    for test in (2*2-11 < -6, 2*2-24 < -6, 24+2+2*11 == 48,
                 2*48-2*60 < -6, 2*60-3 == 117, 2+4*11 == 46,
                 46+8*11+3*64 == 326, 117+3*64 == 309,
                 2*(309+4*64)+2 < 1300, 1300+2*200 < 1800,
                 326+2*128+2*32 < 800, 800+256+2 < 2000,
                 2*800+256+2 < 1900, 4*65+2*2000 == 4260,
                 1300+256 < 1600, 1665+3 < 6000):
        verify("exponents", test)


if __name__ == "__main__":
    tagged_product()
    divergence()
    restriction()
    exponents()
    print(dict(checks))
    print(f"PASS {sum(checks.values())} exact assertions")
