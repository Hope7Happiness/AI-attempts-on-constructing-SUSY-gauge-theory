"""Exact temporal exchanges with noncommuting links. No continuum input."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def ok(name, value):
    assert value, name
    checks[name] += 1


# Signed coordinates 1,i,j,k represented by +/- 1,2,3,4.
table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(p, q):
    return (1 if p*q > 0 else -1)*table[abs(p)-1][abs(q)-1]


def inv(p):
    return p if abs(p) == 1 else -p


def ordered(seq):
    p = 1
    for x in seq:
        p = mul(p, x)
    return p


def orig(n, c, copy, time, axis):
    # Starts are on positive bonds. Axis 1 is temporal, axis 0 tangential.
    source = copy ^ int((time-c) % n >= n//2)
    if source == 0:
        return (0, time, axis), 1
    return (1, (2*c-time-axis) % n, axis), 1-2*axis


def read(data, assignment):
    edge, sign = assignment
    return data[edge] if sign == 1 else inv(data[edge])


def line(data, b, i, t, axis):
    return ordered(data[i, b*t+j*axis, axis] for j in range(b))


def order_checks():
    q = [1, -1, 2, -2, 3, -3, 4, -4]
    for x, y, z in product(q, repeat=3):
        ok('group', mul(x, mul(y, z)) == mul(mul(x, y), z))
        ok('reverse path', inv(ordered((x, y, z))) == ordered(map(inv, (z, y, x))))
    for w in q:
        chains = [(x, y, mul(inv(mul(x, y)), w)) for x, y in product(q, repeat=2)]
        reversed_chains = [tuple(map(inv, reversed(p))) for p in chains]
        ok('conditional inversion', all(ordered(p) == inv(w) for p in reversed_chains))
        for j in range(3):
            ok('change solved endpoint', len({p[:j]+p[j+1:] for p in reversed_chains}) == 64)
    for b in (1, 3, 5, 9):
        n = 32*b
        data = {(i, t, axis): q[(t*t+5*t+3*i+7*axis+t//7) % len(q)]
                for i, t, axis in product(range(2), range(n), range(2))}
        coarse = {(i, t, axis): line(data, b, i, t, axis)
                  for i, t, axis in product(range(2), range(32), range(2))}
        for c in range(32):
            out = {key: orig(n, b*c, *key) for key in data}
            ok('permutation', {e for e, sign in out.values()} == set(data))
            fine = {key: read(data, dest) for key, dest in out.items()}
            for key in coarse:
                ok('ordered terminal restriction',
                   line(fine, b, *key) == read(coarse, orig(32, c, *key)))
            for i in range(2):
                count = 0
                for t in range(n):
                    (source, old, axis), s = out[i, t, 1]
                    tangent, _ = out[i, t, 0]
                    arriving, _ = out[i, (t+1) % n, 0]
                    ok('positive base', tangent == (source, (old+(s < 0)) % n, 0))
                    if arriving[0] != source:
                        count += 1
                        ok('mixed at cut', (t+1-b*c) % (n//2) == 0)
                    else:
                        ok('arrival', arriving == (source, (old+(s > 0)) % n, 0))
                ok('surface count', count == 2)
                ok('antiperiodic full turn', ordered(-1 if (t+1-b*c) % n == 0 else 1
                                                    for t in range(n)) == -1)


def charge_checks():
    # A charge in an open slab. Reflection takes slab j to 2c-1-j.
    for j, c, k in product(range(32), range(32), (1, -1, 2, -9, 3*32**4//2)):
        for shift in (0, 16):
            a = int((j-c) % 32 >= 16)
            r = int((2*c-1-j-shift-c) % 32 >= 16)
            charges = [0, 0]
            charges[a] += 4*k
            charges[1-r] -= 4*k
            ok('index sum', sum(charges) == 0)
            if shift:
                ok('opposite charges', sorted(charges) == [-4*abs(k), 4*abs(k)])
            else:
                ok('two doubles', charges == [0, 0])


def constants():
    for m in range(1, 81):
        k = 4*m
        root_fraction = F(1, 4*m*k*k)
        ok('thin change', m*(k*k*root_fraction+F(1, k)) <= F(1, 2))
        for n in (4*k+1, 5*k, 8*k, 19*k):
            ok('frequency range', 4*k < n and (2*k+1)**4 <= 81*k**4)
            ok('high multiplier', F(4*k, n) < 1)
        # 33 ratios relative to the sector law.
        mass = F(1, 3**m)
        ok('joint lower and upper', mass-mass/4-33*mass/132 == mass/2)
    for b in range(1, 100):
        n = b*32
        for ell in (1, b, min(b, 4)):
            ok('reserved layers', min(n, 32*(ell+4)) <= 160*ell)
    for p in product((F(1, 4), F(2, 3), 1, 2, 9), repeat=6):
        pairs = [x*y for x, y in zip(p[::2], p[1::2])]
        lower = 1
        for x in p:
            lower *= min(1, x)
        ok('one parameter', lower <= min(pairs))


if __name__ == '__main__':
    order_checks()
    charge_checks()
    constants()
    print(dict(checks))
    print(sum(checks.values()), 'exact finite checks passed')
