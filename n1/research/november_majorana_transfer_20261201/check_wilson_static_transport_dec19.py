"""Finite exact checks of the two static Wilson notes for #270.

OpenAI Codex GPT-6 /root under Li Botao. Requires SymPy.
All scalar inequalities below use rational arithmetic. No gauge quadrature.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from sympy import (I, Matrix, Rational, diag, eye, kronecker_product,
                   ones, sqrt, zeros)

hits = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


def spin(l):
    """Angular matrices at doubled label l in descending weight order."""
    plus = zeros(l+1)
    for k in range(1, l+1):
        plus[k-1, k] = sqrt(k*(l+1-k))
    return ((plus+plus.T)/2, (plus-plus.T)/(2*I),
            diag(*(Rational(l, 2)-k for k in range(l+1))))


def coupled_blocks():
    basis = list(eye(3).columnspace())
    s = [I*Matrix.hstack(*(v.cross(w) for w in basis)) for v in basis]
    for l in range(15):
        j = spin(l)
        dim = 3*(l+1)
        ident = eye(dim)
        jc = Rational(l*(l+2), 4)
        dot = sum((kronecker_product(b, a) for a, b in zip(j, s)), zeros(dim))
        row = Matrix.hstack(*j)
        check("divergence", row.H*row + dot**2 + dot == jc*ident)
        change = 2*(ident+dot)
        e = {l+2: l+2}
        if l:
            e[0] = l
        if l >= 2:
            e[-l] = l-2
        total = zeros(dim)
        for delta, out in e.items():
            p = ident
            for q in e:
                if delta != q:
                    p = p*(change-q*ident)/(delta-q)
            check("band", p == p.H and p*p == p)
            check("multiplicity", p.trace() == out+1)
            check("Casimir", (change+jc*ident)*p == Rational(out*(out+2), 4)*p)
            check("lost channel", row.H*row*p == (jc if delta == 0 else 0)*p)
            total += p
        check("resolution", total == ident)
    # One outgoing spin-one bond, five scalar bonds, no other color.
    singlet = Matrix([1, 0, 0, 0, 1, 0, 0, 0, 1])
    full = zeros(9)
    for a in s:
        gauss = kronecker_product(a, eye(3))+kronecker_product(eye(3), a)
        check("Gauss", gauss*singlet == zeros(9, 1))
        full += kronecker_product(a, a)
    check("six directions", (12*eye(9)+2*full)*singlet == 8*singlet)
    # Acting on arbitrary (not Gauss) columns would not give this cancellation.
    check("Gauss needed", (12*eye(9)+2*full) != 8*eye(9))


def kinetic_ratios():
    # Backward continued fractions. At the far end use only 0 < I_{n+1}/I_n < 1.
    # The recurrence alternates the endpoints and encloses every ratio tested.
    for beta in (4, 5, 7, 10, 17, 29, 48, 96, 128, 241):
        h = F(1, beta)
        maximum = 9*beta
        lo, hi = F(0), F(1)
        ratio = {}
        for n in reversed(range(maximum+80)):
            lo, hi = 1/(2*(n+1)*h+hi), 1/(2*(n+1)*h+lo)
            ratio[n] = lo, hi
        for l in range(maximum+1):
            for shift in (0, 2, -2):
                if l+shift < 0 or (l == 0 and shift == 0):
                    continue
                delta = F((l+shift)*(l+shift+2)-l*(l+2), 4)
                if shift > 0:
                    lower = ratio[l+1][0]*ratio[l+2][0]
                    upper = ratio[l+1][1]*ratio[l+2][1]
                elif shift < 0:
                    lower = 1/(ratio[l-1][1]*ratio[l][1])
                    upper = 1/(ratio[l-1][0]*ratio[l][0])
                else:
                    lower = upper = F(1)
                # (sqrt r - 1)^2 <= min((r-1)^2, |r-1|).
                dist = max(abs(lower-1), abs(upper-1))
                rhs = min(dist**2, dist) + (l <= 8*beta)*(delta*h)**2
                check("Bessel", lower > 0 and lower-1+2*h*delta >= rhs/100)
                check("lower slope", lower >= 1-2*h*delta)


def centering():
    # Noncommuting rational B^(1/2), K^(1/2) fixtures in two different sectors.
    for m, n in product(range(3, 9), range(1, 7)):
        b1 = Matrix([[2+n, 1], [1, 2]])
        b2 = Matrix([[3, 1, 1], [1, n+2, -1], [1, -1, 4]])
        k1 = diag(Rational(1, 2), Rational(1, n+2))
        k2 = diag(Rational(1, 4), Rational(1, 9), Rational(1, 2))
        g1, g2 = b1*k1, b2*k2
        t1, t2 = g1.T*g1, g2.T*g2
        p1, p2 = g1*g1.T, g2*g2.T
        a = Matrix([[n, -1], [1, 0], [2, 1]])
        w, v = k2*a*k1.inv(), k2.inv()*a*k1
        h1, h2 = b2.inv()*a*b1, b2*a*b1.inv()
        check("kinetic change", w*g1.T == g2.T*h1)
        check("spatial change", g2*v == h2*g1)
        for t, u, p, out, first, second in (
                (t1, t2, p1, p2, w, h1), (p1, p2, t1, t2, h2, v)):
            left = (first.T*first*t**m).trace()
            right1 = (second.T*second*p**m).trace()
            right2 = (second*second.T*out**m).trace()
            check("trace normalization", (t**m).trace() == (p**m).trace()
                  and (u**m).trace() == (out**m).trace())
            check("Holder", left**m <= right1**(m-1)*right2)
            check("intermediate", left == (second.T*out*second*p**(m-1)).trace())


def force():
    # Matrix commutators implement Leibniz. D commutes with K, and a
    # nonconstant b commutes with B but need not commute with K.
    for n in range(1, 8):
        b = Matrix([[n+2, 1, 1], [1, 3, 1], [1, 1, 2]])
        k = diag(2, 2, n+3)
        d = Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]])
        t = k*b*k
        db = d*b-b*d
        ddb = d*db-db*d
        check("noncommutation", k*b != b*k and d*k == k*d)
        for m in range(3, 9):
            z = t**(m-1)
            check("double commutator",
                  (z*d.T*t*d).trace() ==
                  (z*t*d.T*d).trace()+(z*k*ddb*k).trace()/2)
            for f in (eye(3), b, b**2, ones(3)*0+b.inv()):
                df = d*f-f*d
                v = k.inv()*f*k
                check("force expansion",
                      (z*k*f*db*k).trace() == -(z*k*df*b*k).trace()
                      -2*(z*t*v*d).trace())
                check("force scalar", 2*(z*t*f*d).trace() == -(z*t*df).trace())
                check("conjugated adjoint", v.T == k*f*k.inv())


def absorbing_weights():
    for side in (8, 9, 16, 17):
        def distance(site):
            return sum(min(t % side, (-t) % side) for t in site)

        def move(site, axis, sign):
            return tuple(q+sign*(a == axis) for a, q in enumerate(site))

        for x in product(range(side), repeat=3):
            for i in range(3):
                y = move(x, i, 1)
                r = min(distance(x), distance(y))
                for axis in range(3):
                    if axis == i:
                        continue
                    for sign in (-1, 1):
                        u, v = move(x, axis, sign), move(y, axis, sign)
                        check("local weights", max(distance(u), distance(v)) <= r+2)
    for m, beta, k in product((3, 4, 7, 13), (4, 9, 64, 107), range(0, 51)):
        t = F(k*k, 43*beta)
        check("thermal loss", t**(m-1) <= beta*(t+F(1, beta))**m)
    # d_{r+1} <= 6d_r + C h, in units C h.
    d = 0
    for r in range(100):
        check("path loss", 5*d == 6**r-1)
        d = 6*d+1


if __name__ == "__main__":
    coupled_blocks()
    kinetic_ratios()
    centering()
    force()
    absorbing_weights()
    for label, count in sorted(hits.items()):
        print(f"{label}: {count}")
    print(f"Wilson static transport: {sum(hits.values())} exact assertions")
