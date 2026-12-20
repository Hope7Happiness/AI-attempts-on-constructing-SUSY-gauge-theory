"""Exact tests of the ordered fan, Bianchi products and finite walk."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb
from sympy import Matrix, eye, zeros

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


one = (1, 0, 0, 0)
basis = tuple(tuple(int(i == j) for i in range(4)) for j in range(1, 4))


def mul(q, p):
    r, x, y, z = q
    s, u, v, w = p
    return (r*s-x*u-y*v-z*w, r*u+s*x+y*w-z*v,
            r*v+s*y+z*u-x*w, r*w+s*z+x*v-y*u)


def bar(q):
    return (q[0], -q[1], -q[2], -q[3])


def rot(q, v):
    return mul(mul(q, v), bar(q))


def plus(x, i, n):
    return tuple((a+(j == i)) % n for j, a in enumerate(x))


@lru_cache(None)
def link(x, i):
    l = sum((k+1)*(v+5*k+1)**2 for k, v in enumerate(x))+i
    u, v = ((3, 4), (4, 3), (-3, 4), (4, -3))[(l+i) % 4]
    return (F(u, 5), *(F(v*(j == (l+2*i) % 3), 5) for j in range(3)))


def path(x, word, n):
    z = one
    for i in word:
        z = mul(z, link(x, i))
        x = plus(x, i, n)
    return z


def face(x, i, j, n):
    return mul(path(x, [i, j], n), bar(path(x, [j, i], n)))


def cubes_and_fans():
    wrong = 0
    for n in (5, 6, 9):
        for x in ((0,)*4, (n-1,)*4, (n-2, n-1, 2, 1)):
            for i, j, k in permutations(range(4), 3):
                p = face(x, i, j, n)
                q = rot(link(x, j), face(plus(x, j, n), i, k, n))
                t = face(x, j, k, n)
                u = rot(link(x, i), face(plus(x, i, n), j, k, n))
                v = face(x, i, k, n)
                w = rot(link(x, k), face(plus(x, k, n), i, j, n))
                z = mul(path(x, [i, j, k], n), bar(path(x, [k, j, i], n)))
                check(mul(mul(p, q), t) == z == mul(mul(u, v), w))
                wrong += mul(mul(q, p), t) != z
            for i, j in permutations(range(4), 2):
                for a, b in product(range(1, 5), repeat=2):
                    z = one
                    for l in range(b):
                        for k in reversed(range(a)):
                            y = tuple((r+k*(t == i)+l*(t == j)) % n
                                      for t, r in enumerate(x))
                            g = path(x, [j]*l+[i]*k, n)
                            z = mul(z, rot(g, face(y, i, j, n)))
                        r = mul(path(x, [i]*a+[j]*(l+1), n),
                                bar(path(x, [j]*(l+1)+[i]*a, n)))
                        check(r == z)
                    check(mul(z, bar(z)) == one)
    check(wrong > 0)


def walks():
    for k in range(128):
        p = [comb(2*k, k+a) for a in range(k+1)]+[0]
        w = [p[a]-p[a+1] for a in range(k+1)]
        check(min(w) >= 0)
        check(sum((2*a+1)*v for a, v in enumerate(w)) == 4**k)
        check(sum(w) == p[0] and (k+1)*p[0]**2 <= 16**k)
        for a in range(k+1):
            check(sum(w[a:]) == p[a])
            if a:
                check(sum((2*i+1)*w[i] for i in range(a+1, k+1))
                      <= 4*sum(p[a//2+1:]))
    for n in (5, 6, 11):
        for h in range(1, 5):
            s = zeros(n)
            for i in range(n):
                s[i, (i+1) % n] = 1
            # Commuting translations on a cyclic quotient of the 4-torus.
            a = [s**(1+h*j)-eye(n) for j in range(4)]

            def exterior(t):
                src = list(combinations(range(4), t))
                dst = list(combinations(range(4), t+1))
                m = zeros(len(dst)*n, len(src)*n)
                for i, u in enumerate(dst):
                    for r, b in enumerate(u):
                        j = src.index(u[:r]+u[r+1:])
                        m[n*i:n*(i+1), n*j:n*(j+1)] = (-1)**r*a[b]
                return m

            d, e = exterior(1), exterior(2)
            delta = sum((u.T*u for u in a), zeros(n))
            check(d*d.T+e.T*e == Matrix.diag(*([delta]*6)))
            check(e*d == zeros(4*n))
            p = eye(n)-delta/16
            k = sum((p**j for j in range(2*h)), zeros(n))/16
            check(delta*k == eye(n)-p**(2*h))
            check(p**(2*h) == (p**h).T*p**h)


def rates():
    r, d = F(13, 100), F(51, 200)
    check(3*r+d < 1)
    check(2*d-F(1, 4) == F(26, 100))
    check(r-1 < -F(1, 2)-r and (r+d)/2-1 < -F(1, 2)-r)
    check(F(3, 2)*(r-1) < -1-2*r)
    check(r-F(7, 5) < -1-2*r)


if __name__ == "__main__":
    cubes_and_fans()
    walks()
    rates()
    print(f"PASS Wilson transported flux: {checks} exact checks")
