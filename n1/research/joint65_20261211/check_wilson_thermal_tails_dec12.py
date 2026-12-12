"""Finite algebra for wilson_thermal_tails_dec12.md. Python standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

count = Counter()


def check(key, condition):
    assert condition, key
    count[key] += 1


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b))
                 for row in a)


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def power(a, n):
    out = tuple(tuple(int(i == j) for j in range(len(a))) for i in range(len(a)))
    for _ in range(n):
        out = mul(out, a)
    return out


def adj(a):
    return tuple(zip(*a))


def diag(entries):
    return tuple(tuple(x if i == j else 0 for j in range(len(entries)))
                 for i, x in enumerate(entries))


def tangent():
    # Positive transfers with entries of both signs. H is a sum of two
    # commuting projections. The perturbation does not commute with T.
    for b in (((2, -1, 1), (0, 2, 1), (1, 0, 2)),
              ((1, 2, 0), (-2, 1, 1), (0, 1, -1))):
        a = mul(b, adj(b))
        k = diag((1, 2, 3))
        ts = (mul(mul(k, a), k), mul(mul(adj(b), mul(k, k)), b))
        for n in (2, 4, 6):
            check('centering', tr(power(ts[0], 4*n)) == tr(power(ts[1], 4*n)))
            for T in ts:
                z = tr(power(T, 4*n))
                for h in ((1, 0, 2), (0, 1, 1), (2, 1, 0)):
                    H = diag(h)
                    # Log-convexity checked by the midpoint inequality
                    # and by exact differentiation in the log multiplier.
                    def f(x):
                        W = diag([x**j for j in h])
                        A = mul(W, power(T, 4))
                        D = mul(H, A)
                        R = power(A, n)
                        d = n*tr(mul(H, R))
                        dd = n*tr(mul(mul(H, H), R))
                        dd += n*sum(tr(mul(mul(D, power(A, j)),
                                            mul(D, power(A, n-2-j))))
                                    for j in range(n-1))
                        check('curvature', tr(R)*dd >= d*d)
                        return tr(R), d
                    check('tangent', f(1) == (z, n*tr(mul(H, power(T, 4*n)))))
                    for x in (F(1, 2), F(3, 4), F(4, 3), 2, 4):
                        g, d = f(x)
                        check('midpoint', g*g <= z*f(x*x)[0])
                        check('ordered slope', (x-1)*(d*z-f(1)[1]*g) >= 0)


def reflection():
    def slab(i):
        return ((2+i, 3-i, 0), (i-2, 1, 0), (0, 0, -1-i))
    parity = diag((1, 1, -1))
    for n in (2, 4, 6, 8):
        norms = [tr(power(mul(adj(slab(j)), slab(j)), n//2)) for j in range(3)]
        for pattern in product(range(3), repeat=n):
            a = parity
            for j in pattern:
                a = mul(a, slab(j))
            check('parity Holder', abs(tr(a))**n <= prod(norms[j] for j in pattern))
    # Final exponents in four axes by exact averaging, arbitrary subsets.
    cubes = list(product(range(2), repeat=4))
    for mask in range(1 << len(cubes)):
        data = [(mask >> i) & 1 for i in range(len(cubes))]
        for _ in range(4):
            data = [x+y for x, y in zip(data[::2], data[1::2])]
        check('four axes', data == [mask.bit_count()])
    for m in range(17):
        check('subset sum', sum(comb(m, j)*3**j*5**(m-j)
                                for j in range(m+1)) == 8**m)


def geometry():
    # Both offsets, every plane and a periodic endpoint check.
    for n in (2, 4):
        for a, b in combinations(range(4), 2):
            c = next(i for i in range(4) if i not in (a, b))
            def shift(x, i):
                return tuple((z+(j == i)) % (4*n) for j, z in enumerate(x))
            def face(x, i, j):
                return x, tuple(sorted((i, j)))
            for seed in product((0, 1), repeat=4):
                marks = set()
                for h in product(range(n), repeat=4):
                    x = tuple(4*v+(1 if (v+s) % 2 == 0 else
                                   (2 if i in (a, b) else 3))
                              for i, (v, s) in enumerate(zip(h, seed)))
                    marks.add(face(x, a, b))
                check('density', len(marks) == n**4)
                used = Counter()
                for x, _ in marks:
                    used.update((face(shift(x, c), a, b), face(x, a, c),
                                 face(shift(x, b), a, c), face(x, b, c),
                                 face(shift(x, a), b, c)))
                check('disjoint', not (set(used) & marks))
                check('multiplicity', max(used.values()) <= 2)
                check('five faces', sum(used.values()) == 5*len(marks))
    # Cancel common edges on the five faces of the open unit cube.
    def loop(x, i, j):
        return [x, x ^ i, x ^ i ^ j, x ^ j, x]
    cap = loop(4, 1, 2)
    for i, j in zip((0, 1, 3, 2), (1, 3, 2, 0)):
        loc = cap.index(i ^ 4)
        check('ordered edge', cap[loc+1] == j ^ 4)
        cap[loc:loc+2] = [i ^ 4, i, j, j ^ 4]
    word = []
    for v in cap:
        if len(word) >= 2 and word[-2] == v:
            word.pop()
        else:
            word.append(v)
    check('ordered boundary', word == [4, 0, 1, 3, 2, 0, 4])


def tails():
    for l in range(400):
        weights = list(range(-l, l+1, 2))
        check('weights', 4*sum(2*w >= l for w in weights) >= l+1)
        for beta in (4, 9, 16, 25, 81, 169):
            x = F(l, beta)
            check('log scaling', (1+x/4)**4 >= 1+x)
            # phi <= nu^2/(2 beta), phi <= nu.
            nu = l+1
            check('rationalization', (beta+F(nu*nu, 2*beta))**2 >= beta**2+nu**2)
            check('linear', (beta+nu)**2 >= beta**2+nu**2)
            if l <= beta:
                check('lower tangent', x/(1+x) >= x/2)


if __name__ == '__main__':
    tangent()
    reflection()
    geometry()
    tails()
    print('Wilson thermal tails', dict(count), 'total', sum(count.values()))
