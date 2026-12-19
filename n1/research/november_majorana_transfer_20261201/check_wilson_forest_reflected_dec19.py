"""Exact tests of the folded Wilson trace, including nonmultiplicative compression."""
from collections import Counter
from itertools import product
from random import Random
from sympy import Matrix, Rational as F, diag, eye, kronecker_product, zeros

checks = Counter()


def check(key, condition):
    assert condition, key
    checks[key] += 1


def packing():
    rng = Random(270)
    for b in range(1, 18):
        grid = [(i, j, (i+j) % b) for i, j in product(range(b), repeat=2)]
        for i in range(3):
            check("projection", len({x[:i]+x[i+1:] for x in grid}) == b*b)
        for u in range(1, min(12, b**3)+1):
            rows = rng.sample(list(product(range(b), repeat=3)), u)
            covered = set()
            kept = 0
            for x in grid:
                places = {tuple((i+j) % b for i, j in zip(x, y)) for y in rows}
                if places.isdisjoint(covered):
                    covered.update(places)
                    kept += 1
            check("disjoint", len(covered) == kept*u)
            check("greedy", kept*u*u >= b*b)
        # Every coarse grid, all directions, including the winding ends.
        if b <= 7:
            for n in (2, 3):
                marks = set()
                for x in grid:
                    for y in product(range(n), repeat=3):
                        for d in range(3):
                            for l in range(b):
                                bond = d, tuple((b*y[i]+x[i]+l*(i == d)) % (n*b)
                                                for i in range(3))
                                check("bond", bond not in marks)
                                marks.add(bond)
                check("full", len(marks) == 3*(n*b)**3)


def folded():
    # Commuting Hermitian contractions before compression. Their single
    # compression on a three-dimensional subspace need not commute.
    v = Matrix([1, 2, -2, 1])
    o = eye(4)-v*v.T/5
    c = o[:, :3]
    x, y = diag(1, -1, F(1, 2), 0), diag(-1, 1, 1, F(1, 3))
    g = [eye(4), x, y, x*y]
    ms = [c.T*a*c for a in g]
    check("unital", ms[0] == eye(3))
    check("not multiplicative", ms[1]*ms[2] != ms[3])
    check("not commuting", ms[1]*ms[2] != ms[2]*ms[1])
    kron = kronecker_product
    cc = kron(c, c)
    half = diag(2, 3, 1)
    t = half**2
    ht = kron(half, half)
    for z in (F(1, 5), F(1, 2)):
        before = (eye(16)+z*kron(x, x))*(eye(16)+z*kron(y, y))
        weights = [1, z, z, z*z]
        after = sum((w*kron(a, a) for w, a in zip(weights, ms)), zeros(9))
        check("two copies", after == cc.T*before*cc)
        check("positive", all(before[i, i] > 0 for i in range(16)))
        ell = ht*after*ht
        for h, r in product(range(1, 5), (0, 1)):
            n = 2*h+r
            power = ell**h
            val = (Matrix((t**r).reshape(9, 1)).T*power*eye(3).reshape(9, 1))[0]
            direct = 0
            for s in product(range(4), repeat=h):
                u = eye(3)
                factor = 1
                for j in s:
                    u = half*ms[j]*half*u
                    factor *= weights[j]
                a = (t**r*u*u.T).trace()
                check("positive coefficient", 0 <= a <= (t**n).trace())
                cyclic = eye(3)
                # The extra odd-period step lies between the two copies
                # of the last inserted mark, at the outer boundary of U.
                for j in s[::-1]+s:
                    cyclic *= ms[j]*t
                check("gap parity", a == (cyclic*t**r).trace())
                direct += factor*a
            check("folded", val == direct)
            check("constant", val >= (t**n).trace())
            for bands in (((0,), (1, 2)), ((0, 1), (2,)), ((0, 1, 2),)):
                keep = 0
                jensen = 0
                for band in bands:
                    p = diag(*(int(i in band) for i in range(3)))
                    phi = p*half**n
                    q = phi.reshape(9, 1)
                    factor = max(t[i, i] for i in band)**(-2*h)
                    lo = min(t[i, i] for i in band)
                    hi = max(t[i, i] for i in band)
                    keep += factor*(q.T*power*q)[0]
                    jensen += factor*(q.T*ell*q)[0]**h/(q.T*q)[0]**(h-1)
                    q1 = t*phi
                    for a in ms[1:3]:
                        check("window", (q1*a*q1*a.T).trace()*(phi**2).trace()*hi**2
                              >= (phi*a*phi*a.T).trace()*(q1**2).trace()*lo**2)
                check("discard", val >= keep)
                check("Jensen", keep >= jensen > 0)


def spectral():
    # Log eigenvalues measured on an integral grid, with weights 4^(-i).
    for w in range(2, 42, 2):
        for i, j in product(range(60), repeat=2):
            same = any((i+k)//w == (j+k)//w for k in (0, w//2))
            check("cover", same or 2*abs(i-j) >= w)
            if 2*abs(i-j) >= w:
                check("off band", 2**(i+j) >= 2**(w//2)*4**min(i, j))
    for b, n, u in product(range(1, 50), range(2, 12), range(1, 5)):
        p = (b*b+u*u-1)//(u*u)
        d = p*((b*n)//2)
        check("copies", d*3*u*u >= b**3*n)
        check("ratio", F((b*n)**3, b*d) <= F(3*u*u*n**3, b*n))


if __name__ == "__main__":
    packing()
    folded()
    spectral()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
