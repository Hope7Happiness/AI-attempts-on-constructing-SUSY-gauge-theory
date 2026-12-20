"""Exact checks of kinetic products and full-trace Gram identities."""
from collections import Counter
from fractions import Fraction as Q
from random import Random
from sympy import Matrix, I, eye, zeros

counts = Counter()
rand = Random(27002)


def check(key, result):
    if not result:
        raise AssertionError(key)
    counts[key] += 1


def mat(n):
    return Matrix(n, n, lambda i, j: rand.randrange(-2, 3))


def word(a, n):
    u = eye(n)
    for f in a:
        u = u*f
    return u


def comm(x, y):
    return x*y-y*x


def ordering():
    n = 3
    for m in range(1, 8):
        for t in range(1, 7):
            a = [mat(n) for _ in range(m)]
            b = [mat(n) for _ in range(t)]
            c = mat(n)
            A, B = word(a, n), word(b, n)
            d = sum((word(a[:i], n)*comm(c, f)*word(a[i+1:], n)
                    for i, f in enumerate(a)), zeros(n))
            check("first order", d == comm(c, A))
            d = zeros(n)
            for i, f in enumerate(a):
                for j, g in enumerate(b):
                    d += (word(a[:i], n)*word(b[:j], n)*comm(f, g)
                          *word(b[j+1:], n)*word(a[i+1:], n))
            check("all positions", comm(A, B) == d)
            e = (c-c.T)
            check("second derivative", comm(e*e, A) == comm(e, comm(e, A))+2*comm(e, A)*e)


def cuts():
    for n in range(2, 5):
        for k in range(4):
            u, v = mat(n), mat(n)
            L, F = u.T*u+eye(n), v.T*v+eye(n)
            assert L.det()*F.det() != 0
            X = mat(n)+I*mat(n)
            w, z = L*X*L.inv(), L.inv()*X*L
            r, s = F.inv()*X*F, F*X*F.inv()
            for power in (1, 3, 6):
                rho, sigma = (L*F*F*L)**power, (F*L*L*F)**power
                check("same trace", rho.trace() == sigma.trace())
                check("paired product", ((rho*w.H*z).trace()-(sigma*r.H*s).trace()).expand() == 0)
                # Real part with an arbitrary third Fock term.
                p = mat(n)+I*mat(n)
                g = r-s-p
                y = s+p/2
                diff = (sigma*(r.H*s+s.H*r-2*y.H*y+p.H*p/2-g.H*s-s.H*g)).trace()
                check("negative force", diff.expand() == 0)
            d = mat(n)
            d = d-d.T
            b = F**2
            check("second skew", 2*d*b*d == d**2*b+b*d**2-comm(d, comm(d, b)))


def coefficients():
    for l in range(600):
        cas = lambda j: Q(j*(j+2), 4)
        check("shift", cas(l+1)-cas(l) == Q(2*l+3, 4))
        if l:
            check("down", cas(l-1)-cas(l) == -Q(2*l+1, 4))
    for n in range(-12, 13):
        for m in range(-6, 7):
            for u in range(-4, 5):
                # alpha, scaled derivative of alpha and logarithmic Fock jets.
                a, da, df, ddf = Q(n, 2), Q(m, 5), Q(u, 3), Q(m*n-u, 4)
                b2 = a*a+da+2*a*df+ddf
                cross = -(da+a*(a+df))/2
                check("Fock remainder", b2/2+cross+a*a/4 == a*a/4+(a*df+ddf)/2)
    for i in range(1, 62):
        t = Q(i, 100)
        c = 4*t/(1-t*t)
        root = 2*(1+t*t)/(1-t*t)
        H = c*root
        check("dispersion", H*H == c*c*(c*c+4))
        check("kinetic", H/16-c**4/(16*H) == c*c/(4*H))
        check("Gram determinant", (c*c/H)*(H/16)-(c/4)**2 == 0)
        null = Matrix.diag(1, 0, 0)
        x = Matrix.diag(0, c*c, c*c)
        check("null", null*x == x*null == zeros(3))
    for i in range(1, 101):
        theta = Q(i, 10000)
        check("tails", 2*theta < Q(1, 2))
        check("expansion", Q(1, 2)-3*theta > 0)
    check("Gram rate", Q(1, 12)/4-Q(1, 50) == Q(1, 1200))


if __name__ == "__main__":
    ordering()
    cuts()
    coefficients()
    print(dict(counts))
    print("PASS", sum(counts.values()))
