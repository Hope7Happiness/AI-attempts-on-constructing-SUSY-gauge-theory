"""Rational diagnostics for the local Wilson mass trace, issue 270."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

n = Counter()


def test(key, ok):
    if not ok:
        raise AssertionError((key, n))
    n[key] += 1


def eye(k):
    return [[F(i == j) for j in range(k)] for i in range(k)]


def star(x):
    return list(map(list, zip(*x)))


def lin(a, b, t=1):
    return [[p+t*q for p, q in zip(x, y)] for x, y in zip(a, b)]


def mm(a, b, *tail):
    c = [[sum(p*q for p, q in zip(x, y)) for y in zip(*b)] for x in a]
    return mm(c, *tail) if tail else c


def inverse(a):
    k = len(a)
    rows = [r+t for r, t in zip(a, eye(k))]
    for j in range(k):
        i = next(i for i in range(j, k) if rows[i][j])
        rows[i], rows[j] = rows[j], rows[i]
        d = rows[j][j]
        rows[j] = [v/d for v in rows[j]]
        for i in range(k):
            if i != j:
                rows[i] = [p-rows[i][j]*q for p, q in zip(rows[i], rows[j])]
    return [r[k:] for r in rows]


def shifted(a, s):
    # Realification of A - i s.
    k = len(a)
    return [[a[i % k][j % k] if i//k == j//k else
             (s if i < k else -s)*int(i % k == j % k)
             for j in range(2*k)] for i in range(2*k)]


def trace(x):
    return sum(r[i] for i, r in enumerate(x))


def two_sides():
    for j, s in product(range(-4, 5), [F(1, 19), F(1, 4), F(3, 5)]):
        m = F(j, 13)
        a = [[m, F(2, 7), F(1)], [F(2, 7), -m, F(0)], [F(1), F(0), m]]
        h = shifted(a, s)
        g = inverse(h)
        test('adjoint', inverse(shifted(a, -s)) == star(g))
        # A nonsymmetric transported inverse. No commuting test assumption.
        block = [[v*(F(2, 3) if (i-l) % 3 == 1 else 1)
                  for l, v in enumerate(row)] for i, row in enumerate(g)]
        bm = [[v*(F(2, 3) if (i-l) % 3 == 1 else 1)
               for l, v in enumerate(row)] for i, row in enumerate(star(g))]
        err = lin(mm(h, block), eye(6), -1)
        left = star(lin(mm(star(h), bm), eye(6), -1))
        recovered = lin(lin(block, mm(star(bm), err), -1), mm(left, g, err))
        test('left and right', g == recovered)
        # Check the derivative of (1/4) log det(A^2 + s^2).
        spin = [[F(1), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(1)]]
        c = inverse(lin(mm(a, a), eye(3), s*s))
        real = [r[:3] for r in g[:3]]
        imag = [r[:3] for r in g[3:]]
        test('mass derivative', trace(mm(c, lin(mm(spin, a), mm(a, spin))))/4
             == trace(mm(real, spin))/2)
        test('height derivative', s*trace(c)/2 == trace(imag)/2)


def decoupling():
    for L in range(3, 7):
        mat = [[F(1, 3) if abs(i-j) == 1 else F(2-i, 9) if i == j else F(0)
                for j in range(L)] for i in range(L)]
        mat[0][L-1] = mat[L-1][0] = F(-1, 3)
        for w in range(1, L):
            cut = [[z*int((i < w) == (j < w)) for j, z in enumerate(r)]
                   for i, r in enumerate(mat)]
            for s in (F(1, 32), F(1, 2)):
                a, b = shifted(mat, s), shifted(cut, s)
                g, t = inverse(a), inverse(b)
                test('boundary resolvent', lin(g, t, -1) == mm(g, lin(b, a, -1), t))
                test('cut columns', all(t[i][j] == 0 for i in range(2*L)
                     for j in range(2*L) if (i % L < w) != (j % L < w)))


def shells():
    for j in range(1, 9):
        q, h = F(1, 2**(8*j)), F(1, 2**(2*j))
        total = 0
        for k in range(8*j, -1, -2):
            v = F(1, 2**k)
            # For eigenvalue l, squared norm of (l-iq)^-1 - (l-ih)^-1.
            for mul in (1, F(4, 3), F(7, 4), 2):
                l = mul*v
                actual = (h-q)**2/((l*l+q*q)*(l*l+h*h))
                test('two heights', actual <= min(4/v**2, h*h/v**4))
            total += min(2, h/v)*F(1, 2**(k//2))
        test('sum across h', total <= 6*F(1, 2**j))
    j, q = F(1, 500), F(2, 5)
    test('bottom', 1+3*q/2 == 4*q)
    test('cut', 3*j/4-j/2 == j/4 == F(1, 2000))
    test('vertical', min(1+q, 4*q, F(2)) > 1+F(3, 8)+j/4)
    test('measure', j*F(77, 4) < 2*q)
    for k in range(801):
        r = F(k, 1000)
        w = min(r/2, (1-r)/3)
        test('width', w <= F(1, 5))
        if r >= j:
            test('trace tail', max(w-r-1, 2*w-F(9, 5)) <= -1-j/2)
            test('column tail', max(w, r-w)-2*r-1 <= -1-3*j/2)
    for k in range(4):
        for t in range(k+1):
            test('column derivative', k-t+F(1+t, 2) <= k+F(1, 2))


if __name__ == '__main__':
    two_sides()
    decoupling()
    shells()
    print(dict(n))
    print(sum(n.values()), 'exact checks passed')
