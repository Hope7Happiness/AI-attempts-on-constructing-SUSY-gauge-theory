"""Exact rational tests for the massive quotient. No gauge quadrature."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def mode(k, v, s):
    """Return the quartet factor and its logarithmic mass derivative."""
    if v == 0:
        return s*s, F(2)
    if v == 1:
        return F(1), F(0)
    x = v/((1-v)*s*s)
    # cosh(2u), followed by its logarithmic derivative in s.
    c, dc = 1 + 2*x/(k*k), -4*x/(k*k)
    a, da, b, db = F(1), F(0), c, dc
    for _ in range(1, k):
        a, da, b, db = b, db, 2*c*b-a, 2*dc*b+2*c*db-da
    return v*(b+1)/(b-1), -2*db/(b*b-1)


def lists(k, v, s):
    # Squared mass lists in units of s^2 for k=2,3.
    pos, neg = {
        2: ([2, 2], [4]),
        3: ([F(9, 4), 9, F(9, 4)], [F(27, 4)]*2),
    }[k]
    a = (1-v)*s*s
    p = prod(v+a*t for t in pos) / prod(v+a*t for t in neg)
    d = sum(2*a*t/(v+a*t) for t in pos) - sum(2*a*t/(v+a*t) for t in neg)
    return p, d


def spectral_tests():
    checks = 0
    for k in range(2, 15):
        # Difference between the two finite sums after removing k*(ks/2)^(2h).
        for h in range(1, k+1):
            delta = sum((-1)**abs(l)*comb(2*h, h-l)*((-1)**abs(l//k)-1)
                        for l in range(-h, h+1) if l % k == 0)
            assert (delta == 0) == (h < k)
            checks += 1
        for z in range(25):
            v = F(z, 24)
            response = 0
            for j in range(1, 11):
                s = F(j, 10)
                r, d = mode(k, v, s)
                if k <= 3:
                    assert (r, d) == lists(k, v, s)
                assert r >= v and response <= d <= 2
                assert 2*(1-v/r) <= d
                if k >= 3 and v < 1:
                    y2 = v/((1-v)*s*s)
                    assert r <= v+(1-v)*s*s/(1+4*y2/27)**2
                for b in (3, 9, 27):
                    c = F(b+1, 2*b)
                    assert c*c*v+(1-v)/b**2 <= c*c*max(F(3, 2), (F(2, b+1)/s)**2)*r
                response = d
                checks += 1
    return checks


def pf(a):
    if not a:
        return F(1)
    return sum((-1)**(j+1)*x*pf([[u for l, u in enumerate(row) if l not in (0, j)]
                                  for i, row in enumerate(a) if i not in (0, j)])
               for j, x in enumerate(a[0]) if x)


def source_tests():
    # Two quaternion-paired quartets and four real orthonormal terminal rows.
    # The bordered Pfaffian is computed directly, even at zero eigenvalues.
    checks = 0
    b, c_noise, c = 9, F(4, 9), F(5, 9)
    x = F(1, b)/c
    for t1, t2 in product((0, F(1, 3), 2, 4), repeat=2):
        a = [[F(0)]*8 for _ in range(8)]
        vs = []
        for l, t in enumerate((t1, t2)):
            v, w = F(t*t, 1+t*t), F(t, 1+t*t)
            vs.append(v)
            assert w*w == v*(1-v)
            for i, j, z in ((0, 1, v), (2, 3, -v), (0, 3, w), (1, 2, -w)):
                a[4*l+i][4*l+j] = z
                a[4*l+j][4*l+i] = -z
        assert pf(a) == prod(vs)
        for n in (0, 2, 4):
            for rows in combinations(range(4), n):
                mat = [row+[F(0)]*n for row in a] + [[F(0)]*(8+n) for _ in rows]
                for i, r in enumerate(rows, 8):
                    for j, coeff in ((r, F(3, 5)), (r+4, F(4, 5))):
                        mat[i][j], mat[j][i] = coeff/3, -coeff/3
                    if r % 2 == 1 and r-1 in rows:
                        sign = 1 if r == 1 else -1
                        mat[i][i-1], mat[i-1][i] = sign*c_noise, -sign*c_noise
                value = abs(pf(mat))
                if n == 4 and vs.count(0) == 1:
                    assert value > 0
                for s in (x/4, x, 2*x):
                    for k in (2, 3, 7):
                        r = prod(mode(k, v, s)[0] for v in vs)
                        assert value**4 <= (c*c*max(F(3, 2), (x/s)**2))**n * r**4
                        checks += 1
    return checks


def tilted_tests():
    checks = 0
    data = [(2, (F(0), F(2, 5), F(1))),
            (19, (F(1, 11), F(3, 4), F(1))),
            (1, (F(0), F(0), F(1, 7)))]
    vacuum = sum(w*prod(vs) for w, vs in data)
    for k in (2, 3, 5, 19):
        old = F(0)
        for j in range(1, 45):
            s = F(j, 44)
            z = dz = F(0)
            for w, vs in data:
                factors, derivatives = zip(*(mode(k, v, s) for v in vs))
                z += w*prod(factors)
                dz += w*prod(factors)*sum(derivatives)
            assert old <= dz/z
            assert 1 >= vacuum/z >= 1-dz/(2*z)
            old = dz/z
            checks += 1
    return checks


if __name__ == "__main__":
    print("Exact cases by group", spectral_tests(), source_tests(), tilted_tests())
