"""Exact checks of neighboring complexified kinetic endpoints and static slots."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from sympy import I, Matrix, Rational, eye, diag, zeros, kronecker_product

counts = Counter()


def check(name, value):
    if not value:
        raise AssertionError(name)
    counts[name] += 1


def endpoints():
    one = eye(2)
    sx, sy, sz = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]),
                  diag(1, -1))
    rotations = [(3*one+4*I*s)/5 for s in (sx, sy, sz)]
    for n, m in [(2, 1), (3, 2), (7, 6)]:
        # u = log(n/m) and X = i sigma_3. Both signs are needed.
        d = diag(Rational(m,n), Rational(n,m))
        for g in rotations:
            x = (g * (I*sz) * g.H).expand()
            a = (g*d*g.H).expand()
            check("generator", (x*x).expand() == -one and x.H == -x)
            for r, s, t in product(rotations, repeat=3):
                # Adjacent endpoints use their own original prefixes.
                v = (r.H*a*r*s).expand()
                w = (t.H*a.inv()*t*g).expand()
                check("adjoint argument", v.H == (r.H*a.inv()*r*s).inv().expand())
                h0 = (s*r*g.H*t).expand()
                h1 = (v*r*w.inv()*t).expand()
                hm = ((r.H*a.inv()*r*s)*r*(t.H*a*t*g).inv()*t).expand()
                check("opposite continuation", hm.trace().expand() ==
                      h1.trace().expand().conjugate())
                f = ((h1+hm-2*h0).trace()/4).expand()
                # cosh(2u)-1 = (n/m-m/n)^2/2.
                check("two endpoints", abs(f) <= (Rational(n,m)-Rational(m,n))**2/2)
            p, q, b = one, one, one
            for i, v in enumerate(rotations*4, 1):
                if i % 2:
                    v = v.H
                z = (p.H*a*p*v).expand()
                check("backward link", (z.inv()*z).expand() == one)
                p, q, b = (p*v).expand(), (q*z).expand(), (a*b).expand()
                check("prefix", q == (b*p).expand())


def shifts():
    # In a one-link circle model the half kernel is diagonal in modes.
    # Evaluate the continued kernel by independent Laurent series.
    for m in range(1, 6):
        for q in (Q(2), Q(5, 4), Q(2, 3)):
            for x, y in product((Q(1), Q(2), Q(7, 3)), repeat=2):
                z = sum((x/y)**j*q**(2*j)/(1+j*j)**2 for j in range(-m,m+1))
                a = [((x*q)**j)/(1+j*j) for j in range(-m,m+1)]
                b = [((y/q)**(-j))/(1+j*j) for j in range(-m,m+1)]
                check("composition", z == sum(i*k for i,k in zip(a,b)))
    for n in range(1, 25):
        for j in range(n):
            for i in range(n):
                count = sum((i-k+k-j) % n == (i-j) % n for k in range(n))
                check("Haar contraction", Q(count, n*n) == Q(1,n))


def projections():
    # The regular representation of Z/2, with either static character.
    swap = Matrix([[0,1],[1,0]])
    one = eye(2)
    for sign in [1,-1]:
        u = sign * swap
        p = (one+u)/2
        k = 2*one+swap
        c = Matrix([[2,1],[0,1]])
        b = Matrix([[3,1],[1,3]])
        check("projection", p*p == p and p*k == k*p and c*p != p*c)
        a = b*c*k*p
        h = a*a.H
        check("kernel", h == b*c*k**2*p*c.H*b)
        check("noncommuting", h != b*p*c*k**2*c.H*p*b)
        for n in range(2,9):
            check("trace power", (h**n).trace() == ((a.H*a)**n).trace())
            terms = [b*c*k**2*r*c.H*b for r in [one,u]]
            val = 0
            for bits in product(range(2), repeat=n):
                z = one
                for j in bits:
                    z = z*terms[j]
                val += z.trace()
            check("ordered characters", val == 2**n*(h**n).trace())
    for copies, d in product(range(1, 8),range(1, 7)):
        # One singlet per irrep copy. The unrestricted trace counts dimension.
        p = zeros(d*d)
        for i,j in product(range(d), repeat=2):
            p[i*(d+1),j*(d+1)] = Rational(1,d)
        t = diag(*range(1,copies+1))
        check("multiplicity", p*p == p and p.trace() == 1)
        for n in (1,3,6):
            check("trace divisor", kronecker_product(t**n,p).trace() * d ==
                  kronecker_product(t**n,eye(d)).trace())


if __name__ == "__main__":
    endpoints()
    shifts()
    projections()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")
