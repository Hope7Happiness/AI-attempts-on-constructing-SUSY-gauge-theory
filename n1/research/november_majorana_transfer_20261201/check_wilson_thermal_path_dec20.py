"""Exact finite checks for the Wilson thermal path argument."""
from fractions import Fraction as Q
from itertools import product

from sympy import I, Matrix, Rational as R, diag, eye, trace, zeros

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


def prefixes():
    e = eye(2)
    x, y, z = Matrix([[0, I], [I, 0]]), Matrix([[0, 1], [-1, 0]]), diag(I, -I)
    group = [(3*e+4*g)/5 for g in [x, y, z]]
    rotation = group[2]
    mark = diag(R(2, 3), R(3, 2))

    def apply(links, r):
        a, b = e, e
        out = []
        for j, v in enumerate(links, 1):
            w = (a.inv()*r*a*v).expand()
            out.append(w)
            a, b = (a*v).expand(), (b*w).expand()
            check(b == (r**j*a).expand())
        return out

    for bits in product((-1, 1), repeat=4):
        u = [group[j % len(group)]**s for j, s in enumerate(bits)]
        t = apply(u, mark)
        check(apply(apply(u, rotation), mark) == apply(u, (mark*rotation).expand()))
        check(apply(t, mark.inv()) == [v.expand() for v in u])
        gauge = [group[(i+1) % 3] for i in range(4)]
        gauge.append(gauge[0])

        def moved(q):
            return [(gauge[j]*v*gauge[j+1].H).expand() for j, v in enumerate(q)]

        check(apply(moved(u), (gauge[0]*mark*gauge[0].H).expand()) == moved(t))
        # Each endpoint of a continued kinetic kernel has its own neighbor.
        for j, s in enumerate(bits):
            h, w = u[j]**s, t[j]**s
            for g in group:
                old = trace(h*g.H).expand()
                new = trace(w*g.H).expand()
                check(new.as_real_imag()[0] == R(13, 12)*old)
                check(old.as_real_imag()[1] == 0 and -2 <= old <= 2)
                check((new-old).as_real_imag()[0] <= R(1, 6))
                check((new.conjugate()-old).as_real_imag()[0] <= R(1, 6))


def trace_order():
    # Noncommuting Fock weight, kinetic kernel and imaginary rotations.
    half = Matrix([[2, 1, I], [1, 4, 0], [-I, 0, 3]])
    k = half*half
    w = Matrix([[2, I, 0], [0, 1, -1], [1, 0, 2], [I, 1, 0]])
    b = w.H*w
    g = w*half
    t = (g.H*g).expand()
    check(t.is_positive_definite and b*k != k*b)
    c = diag(2, R(1, 2), 1)
    check(k*c != c*k)
    for s in (-1, 1):
        a = c**s*half
        mark = a.H*b*a
        check((half*mark*half-k*c**s*b*c**s*k).expand() == zeros(3))
        check((half*a.H*b*a*half-(c**s*k).H*b*(c**s*k)).expand() == zeros(3))
        check((mark-a.H*b*a).expand() == zeros(3))
        check((mark-half*c**s*b*c**s*half).expand() == zeros(3))
        check((mark-half*b*c**(2*s)*half).expand() != zeros(3))
        y = (t+R(1, 3)*mark).expand()
        for n in range(2, 10):
            h, r = divmod(n, 2)
            # Rectangular polar order avoids a matrix square root.
            left = trace((g*g.H)**r*(g*y*g.H)**h).expand()
            right = trace(t**r*(t*y)**h).expand()
            check(left == right and left > 0)
            check(trace((g*g.H)**n).expand() == trace(t**n).expand())
    # Jensen on each input eigenvector, exact rational contractions.
    for n in range(3, 13):
        h, r = divmod(n, 2)
        a = diag(1, 2, 3)
        t = a**2
        m = Matrix([[1, I, 0], [1, 1, 1], [-1, 0, 1], [0, 1, I]])
        marked = (t+m.H*m).expand()
        y = a*marked*a
        rhs = 0
        for i in range(3):
            check((y**h)[i, i].expand() >= y[i, i]**h)
            rhs += t[i, i]**n*(marked[i, i]/t[i, i])**h
        check(trace(t**r*y**h).expand() >= rhs)


def packing():
    for n in range(3, 108):
        for length in range(1, n+1):
            d = n*n*(n//length)
            h, r = divmod(n, 2)
            packed = [(start+j) % n for start in range(1, 1+(n//length)*length, length)
                      for j in range(length)]
            check(len(set(packed)) == len(packed))
            check(d*2*length >= n**3)
            check(6*h*d*length >= n**4)
            centers = set(range(0, 2*h, 2))
            check(all((i+1) % n not in centers and (i-1) % n not in centers
                      for i in centers))
            check(len(centers) == h and n-len(centers) == h+r)


def frequencies():
    # Imaginary action on a Fourier component and all nonconstant path modes.
    for length in range(1, 41):
        low = list(range(-((length-1)//2), (length-1)//2+1))
        for mode in (-7, -2, -1, 1, 2, 7):
            check(not set(low).intersection(i+length*mode for i in low))
        for k in range(1, 16):
            for a in (1, 3, 17):
                u = Q(1, 4*a)
                # After factoring beta and L from log(z exp(-cost-2uD)).
                check(-u*k/4-a*u*u+u*k >= u*k/2)
                for j in range(-3, 4):
                    d = (k*length+1)//2+j
                    if 2*d >= k*length:
                        check(-u*k*length/4-a*u*u*length+2*u*d >= u*k*length/2)
    for signs in product((-1, 1), repeat=3):
        # The packing product is a sum over selections before averaging axes.
        factors = [Q(2)**((i-1)*s) for i, s in enumerate(signs)]
        for z in (Q(2, 5), Q(7, 3)):
            y = 1
            for f in factors:
                y *= 1+z*f*f
            expanded = 0
            for subset in product((0, 1), repeat=3):
                term = 1
                for f, active in zip(factors, subset):
                    if active:
                        term *= z*f*f
                expanded += term
            check(y == expanded)


if __name__ == "__main__":
    prefixes()
    trace_order()
    packing()
    frequencies()
    print("PASS", checks)
