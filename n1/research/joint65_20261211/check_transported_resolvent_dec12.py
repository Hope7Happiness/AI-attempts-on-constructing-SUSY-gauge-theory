"""Finite identities only, using exact integer paths and rational matrices."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
import sympy as s

counts = Counter()


def check(name, predicate):
    if not predicate:
        raise AssertionError(name)
    counts[name] += 1


def path(a):
    return [((i+1) if x > 0 else -(i+1)) for i, x in enumerate(a)
            for _ in range(abs(x))]


def reverse(w):
    return [-x for x in w[::-1]]


def paths():
    for a in product(range(-3, 4), repeat=4):
        w = path(a)
        ret = reverse(path(tuple(-x for x in a)))
        check('return', w[::-1] == ret)
        crossings = sum(abs(x*y) for i, x in enumerate(a) for y in a[i+1:])
        check('pair', crossings == sum(abs(w[i]) < abs(w[j])
                                       for i in range(len(w)) for j in range(i+1, len(w))))
        for i in range(4):
            for sign in (-1, 1):
                t = sign*(i+1)
                u = w+[t]
                j = len(w)
                while j and abs(u[j-1]) > abs(t):
                    u[j-1], u[j] = u[j], u[j-1]
                    j -= 1
                check('strip', len(w)-j == sum(abs(x) for x in a[i+1:]))
                if j and u[j-1] == -t:
                    del u[j-1:j+1]
                b = list(a)
                b[i] += sign
                check('endpoint', u == path(b))
                for y in (0, 1, 27, 31):
                    def thermal_sign(word):
                        time, seam = y, 1
                        for step in word:
                            d = (step == 4)-(step == -4)
                            if not 0 <= time+d < 32:
                                seam *= -1
                            time = (time+d) % 32
                        return seam
                    check('seam', thermal_sign(w+[t]) == thermal_sign(u))


def color():
    eye = s.eye(3)
    rot = []
    for perm in permutations(range(3)):
        for signs in product([-1, 1], repeat=3):
            o = eye[list(perm), :]*s.diag(*signs)
            if o.det() == 1:
                rot.append(o)
    check('rotations', len(rot) == 24)
    for o, p in product(rot, repeat=2):
        b = o-eye
        check('trace', -2*s.trace(b) == s.trace(b.T*b))
        check('linear', s.trace(p*b) == s.trace(b)+s.trace((p-eye)*b))
        check('color_bound', s.trace((p-eye)*b)**2 <= s.trace(b.T*b)*s.trace((p-eye).T*(p-eye)))


def resolvent():
    eye = s.eye(3)
    for h, j in product((-2, 0, 3), repeat=2):
        a = s.Matrix([[h, 1, 0], [1, j, 2], [0, 2, 0]])
        b = s.Matrix([[1, 0, 2], [0, -1, 1], [2, 1, 0]])
        for t in (s.Rational(1, 3), 1, 2):
            z = s.I*t
            r0 = (z*eye-a).inv()
            r = (z*eye-a-b).inv()
            check('contour', (r-r0-r0*b*r0-r0*b*r*b*r0).applyfunc(s.cancel) == s.zeros(3))
            g = -r
            for k in (s.zeros(3), -r0, s.Matrix([[0, 2, 1], [-1, 1, 0], [0, 0, 0]])):
                ell = (a+b-z*eye)*k-eye
                check('residual', (k-k*ell+g*ell**2-g).applyfunc(s.cancel) == s.zeros(3))
            check('imaginary', s.simplify(s.im(s.trace(g))-t*s.trace(((a+b)**2+t*t*eye).inv())) == 0)


def clipped():
    x, v, t = s.symbols('x v t', positive=True)
    check('third', s.diff(s.log(x+v*t), v, 3) == 2*t**3/(x+v*t)**3)
    y = s.symbols('y', positive=True)
    a = 3*s.log(1+y)-3*s.log(1+2*y)+s.log(1+3*y)
    check('tail', s.limit(a*(1+1/y)**3, y, 0) == 2)
    for i in range(400):
        x0 = Q(i, 17)
        for h in (Q(1, 7), Q(1), Q(3)):
            lo = 2*h**3/(x0+1+3*h)**3
            hi = 2*h**3/(x0+1)**3
            ratio = ((x0+1+3*h)*(x0+1+h)**3)/((x0+1+2*h)**3*(x0+1))
            # lo <= log(ratio) <= hi via two elementary one-sided comparisons.
            check('positive', ratio >= 1)
            check('log_interval', lo <= 1-1/ratio <= ratio-1 <= hi)
    for velocity, coefficient in [(Q(1), Q(3, 64)), (Q(1, 2), Q(3, 4))]:
        check('coefficient', Q(12, 32)/velocity**4/8 == coefficient)


if __name__ == '__main__':
    paths()
    color()
    resolvent()
    clipped()
    print('transported resolvent', dict(counts), 'total', sum(counts.values()))
