"""Exact diagnostics for the one-mark bound with neutral kernels."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def probes():
    from sympy import I, symbols, cancel, conjugate
    t, m = symbols('t m', real=True, nonzero=True)
    D = 1/(1+I*t)
    v = 1/(1+t*t)
    Dm = D+m*(1-D)
    test('circle', cancel(D+conjugate(D)-2*v) == 0)
    test('mass', cancel(Dm*conjugate(Dm)-v-m*m*(1-v)) == 0)
    A = (1/Dm-1/conjugate(Dm))/(2*(1-m))
    e = m*m*(1-v)/(v+m*m*(1-v))
    test('skew', cancel(A-I*t*(1-e)) == 0)
    aux = (4*A.subs(m, m/2)-A)/3
    test('two masses', cancel(I*t-aux-I*t*e*e.subs(m, m/2)) == 0)


def commutators():
    from sympy import Matrix, diag
    for z in (diag(1, 0, -1), diag(0, 1, 1), diag(-1, 1, -1)):
        def diff(b):
            return z*b-b*z
        for j in range(1, 31):
            b = Matrix([[j+1, 2, -1], [-1, j+1, 3], [2, -1, j+2]])
            a = b.inv()
            d, h, r = diff(b), diff(diff(b)), diff(diff(diff(b)))
            third = (-a*r*a+3*a*h*a*d*a+3*a*d*a*h*a-6*a*d*a*d*a*d*a)
            test('inverse cube', third == diff(diff(diff(a))))
            test('order', diff(a*b) == diff(a)*b+a*diff(b))


def dyadic():
    for z in [F(t, 8) for t in range(0, 1025)]+[F(2**j) for j in range(27)]:
        upper = F(0)
        # Logs replaced by exact dyadic indices. Include all mesh levels.
        r = max(0, (int(z)).bit_length()-1)
        for j in range(27):
            M = F(2**j)
            comm = M**6/(z*z+M*M)**4
            change = min(1, z**-2, M**8*z**-10) if z else 0
            bound = min(z**-2, M**6*z**-8) if z > 1 else 1
            test('commutator', comm <= bound)
            test('return to first mass', change <= bound)
            upper += F((1+j)**2, 2**(4*j))*bound
        test('summed', upper <= 12*(r+1)**2*min(1, z**-6 if z else 1))
    for j in range(1, 12):
        b = 3**j
        N, x = 32*b, F(2, b+1)
        test('physical strength', 48 <= N*x <= 64)
        for a in range(21):
            v = F(a, 20)
            for t in (F(1, N), F(1, 16), F(1, 2)):
                test('shifted denominator', v+(t/2)**2*(1-v) >= (v+t*t)/4)
                if v:
                    e = lambda m: m*m*(1-v)/(v+m*m*(1-v))
                    test('soft', (e(t)*e(t/2))**2 <= min(1, t**8/v**4))


def marks():
    for values in product((F(0), F(1, 13), F(3, 7), F(1)), repeat=5):
        p0 = prod(values)
        coeff = [prod(v if i != l else 1-v for i, v in enumerate(values))
                 for l in range(len(values))]
        test('positive', sum(c for c, v in zip(coeff, values) if v) ==
             p0*sum((1-v)/v for v in values if v))
        reduced = prod(v for v in values if v)
        test('forced', sum(c for c, v in zip(coeff, values) if not v) ==
             reduced*int(values.count(0) == 1))


if __name__ == '__main__':
    probes()
    commutators()
    dyadic()
    marks()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
