"""Finite exterior and positive-kernel checks for the Wilson spatial representation."""
from fractions import Fraction as Q
from itertools import combinations, product

from sympy import I, Matrix, Rational, zeros

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


# Interleave bar(psi_i),psi_i. Products of masks are exterior products.
def add(*terms):
    out = {}
    for term in terms:
        for mask, coef in term.items():
            out[mask] = out.get(mask, 0)+coef
    for mask, coef in out.items():
        if hasattr(coef, 'expand'):
            out[mask] = coef.expand()
    return {mask: coef for mask, coef in out.items() if coef != 0}


def scale(x, term):
    return {mask: x*v for mask, v in term.items() if x*v != 0}


def wedge(x, y):
    out = {}
    for i, s in x.items():
        for j, t in y.items():
            if i & j:
                continue
            parity = 0
            bits = j
            while bits:
                bit = bits & -bits
                parity ^= (i // (bit*2)).bit_count() & 1
                bits ^= bit
            k = i | j
            out[k] = out.get(k, 0)+(-1)**parity*s*t
    return add(out)


def pair(i, j):
    return wedge({1 << i: 1}, {1 << j: 1})


def directions(n):
    d = [scale(-1, pair(2*i, 2*i+1)) for i in range(n)]
    for i, j in combinations(range(n), 2):
        d.append(scale(-1, wedge({1 << (2*i): 1, 1 << (2*j): 1},
                                 {1 << (2*i+1): 1, 1 << (2*j+1): 1})))
        diag = add(d[i], scale(-1, d[j]))
        for a in (1, I):
            pairing = add(scale(-a, pair(2*i+1, 2*j+1)),
                          scale(a.conjugate(), pair(2*i, 2*j)))
            check(wedge(pairing, pairing) == scale(2, wedge(d[i], d[j])))
            check(wedge(diag, pairing) == {})
            d.append(add(diag, pairing))
    for x in d:
        check(not wedge(x, x))
    check(len(d) == n+3*n*(n-1)//2)
    # Real and imaginary components of each pairing and the symmetric block.
    if n <= 5:
        rows = []
        for x in d:
            row = []
            for i, j in combinations(range(2*n), 2):
                z = x.get((1 << i)+(1 << j), 0)
                row.extend((z, 0) if isinstance(z, int) else z.as_real_imag())
            rows.append(row)
        check(Matrix(rows).rank() == len(d))
    return d


def sign_tests():
    for n in range(1, 13):
        d = directions(n)
        if n <= 5:
            for x, y in product(d, repeat=2):
                check(wedge(x, y) == wedge(y, x))
    d = directions(2)
    delta = Q(1, 12)
    # The signed characters perturb first and second moments simultaneously.
    for i, j in combinations(range(len(d)), 2):
        for u, v, w in product((-1, 0, 1), repeat=3):
            av = {}
            for a, b in product((-1, 1), repeat=2):
                p = Q(8+u*a+v*b+w*a*b, 32)
                check(Q(1, 8) <= p <= Q(3, 8))
                x, y = scale(delta*a, d[i]), scale(delta*b, d[j])
                marks = wedge(add({0: 1}, x), add({0: 1}, y))
                z = add(x, y)
                check(marks == add({0: 1}, z, scale(Q(1, 2), wedge(z, z))))
                av = add(av, scale(p, marks))
            target = add({0: 1}, scale(delta*u/8, d[i]), scale(delta*v/8, d[j]),
                         scale(delta**2*w/8, wedge(d[i], d[j])))
            check(av == target)


def finite_convolution():
    # Rational exponential kernel on a cyclic subgroup. Q includes a pairing
    # and has a nonzero quartic term in its exponential.
    d = directions(2)
    angles = (1, 0, -1, 0)
    for t in (8, 17, 129, 257):
        weights = [Q(t)**r for r in angles]
        k = Matrix(4, 4, lambda i, j: weights[(i-j) % 4]/sum(weights))
        check(k.is_positive_definite)
        check(k*Matrix.ones(4, 1) == Matrix.ones(4, 1))
        shift = Matrix(4, 4, lambda i, j: int((i-j) % 4 == 1))
        check(k.inv()*shift == shift*k.inv())
        exps = []
        for i in range(4):
            x = add(scale(angles[i], d[0]), scale(angles[(i-1) % 4], d[1]),
                    scale(angles[i], add(d[3], scale(-1, d[0]), d[1])))
            exps.append(add({0: 1}, x, scale(Q(1, 2), wedge(x, x))))
        check(any(15 in p for p in exps))
        f = Matrix(4, 16, lambda i, j: exps[i].get(j, 0))
        inv = k.inv()*f
        check(inv[:, 0] == Matrix.ones(4, 1))
        check(k*inv == f)
        for source in range(16):
            # All ordered basis words, including saturation, remain exact.
            mark = Matrix(16, 16, lambda i, j: wedge({int(i): 1}, {source: 1}).get(j, 0))
            check(k*(inv*mark) == f*mark)


def imaginary_marks():
    # The countertest with a real rotation has a genuine linear cost.
    a, b = Rational(3, 5), Rational(4, 5)
    h = Matrix.diag(a+I*b, a-I*b)
    x = Matrix.diag(I, -I)
    check(x.H == -x and (h.H*h).expand() == Matrix.eye(2))
    check((x*h).trace().expand()/2 == -b)
    check((I*x*h).trace().expand()/2 == -I*b)
    check(((I*x)**2*h).trace().expand()/2 == a)
    # The real part of the exponent is log modulus of the exponential.
    y = Matrix([[0, 1], [-1, 0]])
    z = Matrix([[0, I], [I, 0]])
    factors = [h, a*Matrix.eye(2)+b*y, a*Matrix.eye(2)+b*z, h.H]
    for axes in product((x, y, z), repeat=4):
        for signs in product((-1, 1), repeat=4):
            f, df = Matrix.eye(2), zeros(2)
            for j, (u, gen, sign) in enumerate(zip(factors, axes, signs)):
                g, dg = (u, gen*u) if sign == 1 else (u.H, -u.H*gen)
                df = df*g+(j+1)*f*dg
                f = f*g
            derivative = df.trace().expand()
            check(derivative.as_real_imag()[1] == 0)
            check((I*derivative).as_real_imag()[0] == 0)


def contacts():
    c = Matrix([[0, 1], [0, 0]])
    for b in (Rational(1, 5), Rational(7, 4), 4):
        for e in (Rational(1, 7), Rational(1, 10)):
            f = zeros(2)
            contact = zeros(2)
            for s in (-1, 1):
                x = Matrix.diag(b+s*e, 1)
                check(x.is_positive_definite)
                f += x/2
                contact += c*x*c.H/2
            check(f == Matrix.diag(b, 1))
            check(contact == Matrix.diag(1, 0))
            check(c*f*c.H == contact)
            # The anti-ordered contact differs from the product by -1/b.
            check(-contact-f*c.H*f.inv()*c*f == -f/b)
            check(contact+f*c.H*f.inv()*c*f == f/b)
    for n in range(4, 11):
        for m in (Q(-7, 8), Q(-1, 2), Q(0), Q(1, 2)):
            delta = (1+m)/12
            for k in range(n):
                # On the three-dimensional periodic graph all six incident
                # shifts retain the lower diagonal margin, even at saturation.
                count = sum(int((x+j) % n == k) for x in range(n)
                            for j in (-1, 1) for _ in range(3))
                check(count == 6)
                check(m+4-3-count*delta == (1+m)/2)


if __name__ == "__main__":
    sign_tests()
    finite_convolution()
    imaginary_marks()
    contacts()
    print("PASS", checks)
