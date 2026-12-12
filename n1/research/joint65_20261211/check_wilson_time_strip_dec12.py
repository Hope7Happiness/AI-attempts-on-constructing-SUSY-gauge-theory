"""Exact checks of path order, positive mark, pressure rows and spectral reading."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb

counts = Counter()


def ok(c, t):
    assert t, c
    counts[c] += 1


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(v, w)) for w in zip(*b)) for v in a)


def add(a, b, z=1):
    return tuple(tuple(x+z*y for x, y in zip(v, w)) for v, w in zip(a, b))


def diag(d):
    return tuple(tuple(v if j == i else 0 for j in range(len(d))) for i, v in enumerate(d))


def transpose(a):
    return tuple(zip(*a))


def trace(a):
    return sum(r[i] for i, r in enumerate(a))


def qmul(p, q):
    a, b, c, d = p
    x, y, z, w = q
    return (a*x-b*y-c*z-d*w, a*y+b*x+c*w-d*z,
            a*z+c*x+d*y-b*w, a*w+d*x+b*z-c*y)


def qstar(q):
    return q[0], -q[1], -q[2], -q[3]


def path():
    unit = (1, 0, 0, 0)
    options = [(F(3, 5), F(4, 5), 0, 0), (F(5, 13), 0, F(12, 13), 0),
               (F(8, 17), 0, 0, F(15, 17))]
    for d in (1, 2, 3):
        for x in product(options, repeat=d):
            for y in product(options, repeat=d):
                p, q, loop, cost = unit, unit, unit, 0
                for a, b in zip(x, y):
                    loc = qmul(b, qstar(a))
                    loop = qmul(qmul(qmul(q, loc), qstar(q)), loop)
                    cost += 1-loc[0]
                    p = qmul(p, a)
                    q = qmul(q, b)
                ok('ordered filling', loop == qmul(q, qstar(p)))
                ok('chord cost', 1-qmul(qstar(p), q)[0] <= d*cost)
                for i in range(d):
                    z = unit
                    for j, a in enumerate(x):
                        z = qmul(z, y[i] if i == j else a)
                    ok('partial trace linear term', qmul(qstar(p), z)[0] ==
                       qmul(qstar(x[i]), y[i])[0])


def kinetic():
    # Check the Clebsch coefficient of chi_(1/2) on every central power.
    for l in range(48):
        def weight(n, k):
            return F(comb(n, (n-k)//2), 2**n) if n >= abs(k) and not (n-k) % 2 else F(0)
        def val(n, k):
            return (weight(n, k)-weight(n, k+2))/(k+1)
        for n in range(52):
            a = (l+2)*val(n, l+1)
            b = l*val(n, l-1) if l else 0
            ok('character product', (a+b)/(2*(l+1)) == val(n+1, l))
        ok('linear cancellation', F(l*(l+2)-l*l, 4*(l+1)) < F(1, 2))
    for c in range(-160, 161):
        x = F(c, 16)
        u = 1+x+2*x*x
        ok('positive logarithmic comparison', u >= F(7, 8)
           and 1-1/u >= x-2*x*x)
    # Symmetric marks coupled to a noncommuting diagonal correction.
    for x, y, q in product(range(-4, 5), repeat=3):
        s = ((x, y), (y, q))
        d = diag((x*x+y*y+abs(y*(x+q))+2, y*y+q*q+abs(y*(x+q))+1))
        def pd(a):
            return a[0][0] >= 0 and a[1][1] >= 0 and a[0][0]*a[1][1] >= a[0][1]**2
        ok('relative square', pd(add(d, mul(s, s), -1)))
        for n in range(-7, 8):
            z = F(n, 11)
            shift = add(add(diag((F(1, 8),)*2), s, z), d, 2*z*z)
            ok('bounded compression', pd(shift))


def curl():
    # Exact four-dimensional grids with rational 4 sin^2, and geometric sums.
    for n, a in ((2, (0, 4)), (3, (0, 3, 3)), (4, (0, 2, 4, 2)),
                 (6, (0, 1, 3, 4, 3, 1))):
        for d in range(1, n+1):
            mean, correction = F(0), F(0)
            for v in product(range(n), repeat=4):
                h = sum(a[j] for j in v)
                if h == 0:
                    continue
                s = F(a[d*v[1] % n], a[v[1]]) if v[1] else F(d*d)
                mean += s*F(a[v[0]]+a[v[1]], h)
                correction += F(a[d*v[1] % n], h)
            ok('curl mean', F(3, 2)*mean == F(n**4*d-d*d, 2)+correction)
    for n in range(3, 65):
        for d in range(1, n):
            count = n//d
            paths = [set(range(j*d, (j+1)*d)) for j in range(count)]
            ok('disjoint', len(set.union(*paths)) == count*d and n <= 2*count*d)
            if d > n//3:
                continue
            hits = [sum(all((x+r-t) % n < n//2 for r in range(d+1))
                        for t in range(n)) for x in range(count)]
            ok('common translations', set(hits) == {n//2-d})


def trace_checks():
    for a, b, x, y in product(range(1, 6), repeat=4):
        t = diag((a, b))
        u = ((F(3, 5), -F(4, 5)), (F(4, 5), F(3, 5)))
        c = mul(mul(transpose(u), diag((x, y))), u)
        w = mul(t, c)
        q = diag((1, 1))
        for n in range(1, 9):
            q = mul(q, w)
            ok('trace diagonal Jensen', trace(q) >= w[0][0]**n+w[1][1]**n)
            z = a**n+b**n
            vals = [trace(mul(mul(mul(diag((a**(n-h), b**(n-h))),
                          transpose(u)), diag((x**h, y**h))), u))/z for h in range(n+1)]
            ok('positive endpoint', vals[0] == 1 and vals[-1] == F(x**n+y**n, z))
            for h in range(1, n):
                ok('time convexity', vals[h]**2 <= vals[h-1]*vals[h+1]
                   and vals[h] >= vals[1]**h)


if __name__ == '__main__':
    path()
    kinetic()
    curl()
    trace_checks()
    print(dict(counts))
    print(sum(counts.values()), 'finite checks passed')
