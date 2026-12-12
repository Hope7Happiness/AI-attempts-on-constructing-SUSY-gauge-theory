"""Exact grid, winding, and full spin-color symbol checks. No Haar sampling."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod
import sympy as s


checks = Counter()


def check(name, value):
    if not value:
        raise AssertionError(name)
    checks[name] += 1


def tree(x):
    return [i for i, length in enumerate(x) for _ in range(length)]


def swaps(n, start, goal):
    # Match the next desired axis to its leftmost unused letter.
    word = start.copy()
    faces = set()
    for i, wanted in enumerate(goal):
        j = word.index(wanted, i)
        while j > i:
            x = tuple(word[:j-1].count(k) % n for k in range(4))
            key = (x, tuple(sorted(word[j-1:j+1])))
            if key in faces or word[j-1] == word[j]:
                raise AssertionError("repeated face")
            faces.add(key)
            word[j-1], word[j] = word[j], word[j-1]
            j -= 1
    check("word", word == goal)
    return len(faces)


def winding():
    for n in range(3, 8):
        for x in product(range(n), repeat=4):
            for i in range(4):
                y = list(x)
                y[i] = (x[i]+1) % n
                wrap = y[i] == 0
                # On a wrap, move the last step past the later runs first.
                a = tree(x)+[i]
                if wrap:
                    # Earlier-axis swaps use only pairs (j,i), j<i.
                    mid = tree(x[:i])+[i]*n+tree(tuple([0]*(i+1))+x[i+1:])
                    count = swaps(n, a, mid)+swaps(n, mid, [i]*n+tree(y))
                    check("wrap", count == sum(x[i+1:])+n*sum(x[:i])
                          and count <= 3*n*n)
                else:
                    check("interior", swaps(n, a, tree(y)) == sum(x[i+1:]))
                # Four commuting exponents in coordinates of the chosen roots.
                check("flat", all(y[k]-x[k]+n*int(wrap and i == k)
                                  == int(i == k) for k in range(4)))
        for i, j in combinations(range(4), 2):
            check("square", swaps(n, [i]*n+[j]*n, [j]*n+[i]*n) == n*n)


def mult(a, b):
    u, v = a[1:], b[1:]
    return (a[0]*b[0]-sum(x*y for x, y in zip(u, v)),) + tuple(
        a[0]*v[i]+b[0]*u[i]+u[i-2]*v[i-1]-u[i-1]*v[i-2]
        for i in range(3))


def quaternion():
    group = []
    for v in product(range(-2, 3), repeat=3):
        r = sum(x*x for x in v)
        group.append((Q(1-r, 1+r),)+tuple(Q(2*x, 1+r) for x in v))
    for a, b in combinations(group, 2):
        diff = sum((x-y)**2 for x, y in zip(mult(a, b), mult(b, a)))
        u, v = a[1:], b[1:]
        s1 = sum(x*x for x in u)
        s2 = sum(y*y for y in v)
        dot = sum(x*y for x, y in zip(u, v))
        check("quaternion", diff == 4*(s1*s2-dot*dot))
        if s1:
            perp = sum((y-x*dot/s1)**2 for x, y in zip(u, v))
            check("axis", diff == 4*s1*perp)


def symbols():
    # Clifford representation of check_wilson_signed_pressure_dec12.py.
    pauli = [s.Matrix([[0, 1], [1, 0]]),
             s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
    gamma = [s.diag(1, 1, -1, -1)] + [
        s.zeros(2).row_join(s.I*p).col_join((-s.I*p).row_join(s.zeros(2)))
        for p in pauli]
    eye = s.eye(12)
    for first in (s.I, -s.I):
        for space in product([1, -1, s.I, -s.I], repeat=3):
            phases = [first, *space]
            w = [1-s.re(z) for z in phases]
            sine = [s.im(z) for z in phases]
            v = sum((s.I*t*g for t, g in zip(sine, gamma)), s.zeros(4))
            v = s.kronecker_product(v, s.eye(3))
            for m in [s.Rational(-1, 2), s.Rational(-1, 2592),
                      0, s.Rational(1, 3), 1]:
                dw = (m+sum(w))*eye+v
                square = (m*m+2*(1+m)*sum(w)
                          +2*sum(x*y for x, y in combinations(w, 2)))
                check("wilson", (dw.H*dw-square*eye).applyfunc(s.expand) == s.zeros(12) and square >= m*m)
                check("pf_power", s.expand(dw.det()) == square**6)
                check("derivative", s.trace(dw.H+dw)/4 == 6*(m+sum(w)))
            a = sum(w)-1
            length = s.sqrt(a*a+sum(t*t for t in sine))
            polar = (a*eye+v)/length
            check("unitary", (polar.H*polar-eye).applyfunc(s.expand) == s.zeros(12))
            d = (eye+polar)/2
            q = (1+a/length)/2
            for m in [0, s.Rational(1, 5), 1]:
                dm = m*eye+(1-m)*d
                qm = m*m+(1-m*m)*q
                check("overlap", (dm.H*dm-qm*eye).applyfunc(s.expand)
                      == s.zeros(12))
                check("monotone", qm >= q and qm >= m*m and qm <= 1)


def clipping():
    for m in [Q(1, 243), Q(1, 16), Q(1, 2), Q(4, 5), Q(1)]:
        for slots in product([m, (1+m)/2, Q(1), Q(2)], repeat=6):
            k = sum(t < Q(1, 2) for t in slots)
            increase = prod(max(t, Q(1, 2)) for t in slots)/prod(slots)
            check("determinant", 1 <= increase <= m**(-k))
    check("scale", 3-10*Q(1, 2) == -2 and Q(1, 10) > Q(1, 12))


if __name__ == "__main__":
    winding()
    quaternion()
    symbols()
    clipping()
    print(dict(checks))
    print(sum(checks.values()), "finite identities passed")
