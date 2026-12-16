"""Exact resolvent and exponent checks for unequal spectral heights."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def resolvents():
    import sympy as sp
    i = sp.I
    eye = sp.eye(2)
    C = sp.diag(1, -1)
    # Hermitian chirality times a mass-dependent stencil. The first
    # unregularized example has a zero slot at the origin.
    for k in (0, 1, 3):
        A0 = sp.Matrix([[k, k*(1+i)], [k*(1-i), 2*k]])
        free = sp.Matrix([[2, 1-i], [1+i, -3]])
        m, t = sp.symbols('m t', real=True)
        A = A0+m*C
        delta = (A*A+t*t*eye).det()
        for mass in (sp.Rational(-1, 7), sp.Integer(0), sp.Rational(1, 7)):
            a = A.subs(m, mass)
            if mass == 0:
                test('kernel', a.det() == 0)
            for z in (sp.Rational(1, 32), sp.Rational(1, 5), sp.Rational(3, 2)):
                subst = {m: mass, t: z}
                G = (a-i*z*eye).inv()
                dm = sp.diff(delta, m).subs(subst)/(4*delta.subs(subst))
                dt = sp.diff(delta, t).subs(subst)/(4*delta.subs(subst))
                test('mass trace', sp.simplify(dm-sp.re(sp.trace(G*C))/2) == 0)
                test('height trace', sp.simplify(dt-sp.im(sp.trace(G))/2) == 0)
                for shape in (sp.zeros(2), eye, sp.Matrix([[i, 1], [3, -i]])):
                    K = (free+mass*C-i*z*eye).inv()+shape
                    Kminus = (free+mass*C+i*z*eye).inv()+shape.T
                    L = (a-i*z*eye)*K-eye
                    Lminus = (a+i*z*eye)*Kminus-eye
                    middle = Lminus.H*G*L
                    cost = Kminus.H*L-middle
                    test('two sides', (G-K+cost).applyfunc(sp.expand) == sp.zeros(2))
                    test('reversed integral', sp.expand(sp.trace(C*(K-G))-sp.trace(C*cost)) == 0)
                    h = sp.Rational(5, 2)
                    Gh = (a-i*h*eye).inv()
                    test('middle', (G-Gh-i*(z-h)*G*Gh).applyfunc(sp.expand) == sp.zeros(2))


def heights():
    a, q, J = F(1, 2000), F(2, 5), F(1, 500)
    test('low band', 1+3*q/2 == 4*q)
    test('resolvent', 3*J/4-J/2 == J/4 == a)
    test('tail', J*F(77, 4) < 2*q)
    test('previous descent', q+1 < F(5, 9)+1+a)
    for j in range(1001):
        u = F(5, 9)*j/1000
        z = max(q, u+a)
        test('ordered', 0 < q <= z < 1)
        test('lowest', 4*q-z > 1+a)
        test('descent', min(z+1, 4*q) >= u+1+a and 4*q > u+1+a)
        test('free', 2 > u+1+a)
        test('width', 2-z > 0 and J-J/2 > 0)
    for j in range(8, 101):
        h = F(1, 2**2)
        z = F(1, 2**j)
        q0 = F(1, 2**6)
        for v in [F(1, 2**k) for k in range(1, 9)]:
            # Squared absolute value of the difference for real eigenvalue v.
            d2 = (z-h)**2/((v*v+z*z)*(v*v+h*h))
            test('band', d2 <= (h/v**2)**2 and d2 <= 4/z**2)
            test('low shift', 0 < z <= q0 < h)


if __name__ == '__main__':
    resolvents()
    heights()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
