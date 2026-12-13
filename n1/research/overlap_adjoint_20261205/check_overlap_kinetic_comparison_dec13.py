"""Exact identities in noncommuting unitary shifts and the Clifford algebra."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product

checks = Counter()


def check(key, ok):
    if not ok:
        raise ArithmeticError(key)
    checks[key] += 1


def reduce_path(p):
    q = []
    for i in p:
        if q and q[-1] == -i:
            q.pop()
        else:
            q.append(i)
    return tuple(q)


def terms(seq):
    z = defaultdict(F)
    for k, c in seq:
        z[k] += c
    return {k: v for k, v in z.items() if v}


def add(*args):
    return terms(t for a in args for t in a.items())


def sc(x, a):
    return terms((k, x*v) for k, v in a.items())


def sub(a, b):
    return add(a, sc(-1, b))


identity = {((), ()): F(1)}


def mul(*args):
    a = identity
    for b in args:
        out = []
        for (u, g), x in a.items():
            for (v, f), y in b.items():
                sign = (-1)**sum(i > j for i in g for j in f)
                blade = tuple(sorted(set(g) ^ set(f)))
                out.append(((reduce_path(u+v), blade), sign*x*y))
        a = terms(out)
    return a


def adj(a):
    return terms(((tuple(-i for i in u[::-1]), g),
                  x*(-1)**(len(g)*(len(g)-1)//2)) for (u, g), x in a.items())


def comm(a, b):
    return sub(mul(a, b), mul(b, a))


def gamma(i):
    return {((), (i,)): F(1)}


def shifts(i, h):
    p = {((i,)*h, ()): F(1)}
    z = sub(p, identity)
    w = sub(identity, sc(F(1, 2), add(p, adj(p))))
    d = sc(F(1, 2*h), sub(p, adj(p)))
    return z, w, d


axes = (1, 2, 3, 4)
stencil = {}
for i, h in product(axes, (1, 2, 4, 8, 16)):
    z, w, d = shifts(i, h)
    check('positive', mul(adj(z), z) == sc(2, w))
    check('adjoints', w == adj(w) and adj(d) == sc(-1, d))
    check('doubling', shifts(i, 2*h)[2] == mul(sub(identity, w), d))
    check('derivative', mul(z, d) == sc(-F(1, h), mul(w, add(z, sc(2, identity)))))
    if h == 1:
        stencil[i] = add(w, mul(gamma(i), d))
        check('same direction', mul(adj(stencil[i]), stencil[i]) ==
              add(stencil[i], adj(stencil[i])))


def expansion(i, j, h, k):
    z, w, d = shifts(i, h)
    e = shifts(j, k)[2]
    rem = add(mul(w, comm(d, e)), sc(F(1, 2), add(
        mul(adj(z), comm(z, e), d), mul(comm(adj(z), e), z, d))))
    check('scale difference', rem == sub(comm(d, e), comm(shifts(i, 2*h)[2], e)))
    return rem


full = sub(add(*stencil.values()), identity)
parts = []
for i, j in combinations(axes, 2):
    z, w, d = shifts(i, 1)
    _, b, e = shifts(j, 1)
    term = sc(F(1, 2), mul(adj(z), comm(z, b)))
    cross = add(mul(adj(z), b, z), term, adj(term),
                mul(gamma(j), comm(w, e)), mul(gamma(i), comm(b, d)),
                sc(-1, mul(gamma(i), gamma(j), comm(d, e))))
    check('positive pair', cross == add(mul(adj(stencil[i]), stencil[j]),
                                        mul(adj(stencil[j]), stencil[i])))
    parts.append(cross)
    total = {}
    for h in (1, 2, 4, 8, 16):
        total = add(total, expansion(i, j, h, h), sc(-1, expansion(j, i, h, 2*h)))
        endpoints = comm(shifts(i, 2*h)[2], shifts(j, 2*h)[2])
        check('telescope', add(total, endpoints) == comm(d, e))
check('full spin', mul(adj(full), full) == add(identity, *parts))
blade = mul(*(gamma(i) for i in axes))
check('reverse', mul(blade, full, blade) == adj(full))

# The exact scalar recurrence for W(2h) on a unitary eigenphase.
for p in range(1, 21):
    for j in range(26):
        w = F(p, 10*4**j)
        energy = w
        total = 0
        for n in range(8):
            total += w*w/4**n
            check('square sum', total <= 16*energy)
            w = 2*w*(2-w)

# S+X+H+H*=(1+U)S(1+U*) for H=US, X=USU*.
for i, j in product(axes, repeat=2):
    u = shifts(i, 1)[0]
    u = add(u, identity)
    s = add(identity, shifts(j, 1)[1])
    x = mul(u, s, adj(u))
    d = sc(F(1, 2), add(identity, u))
    check('polar', sc(4, mul(d, s, adj(d))) == add(s, x, mul(u, s), adj(mul(u, s))))

# Coordinate models of the two distinct min--max restrictions, including equality.
for n in range(1, 10):
    for t, shift, weight in product(range(5), range(9), range(1, 6)):
        l = [(3*z*z+shift) % 13 for z in range(n)]
        w = [(5*z+2*shift) % weight for z in range(n)]
        b = [max(0, x-y) for x, y in zip(l, w)]
        kept = {z for z in range(n) if b[z] <= t}
        small = {z for z in range(n) if l[z] <= 2*w[z]}
        check('codimension', len(kept)-len(kept-small) <= len(small))
        check('kinetic', all(l[z] <= 2*t for z in kept-small))
        check('threshold', len(kept) <= sum(x-y <= t for x, y in zip(l, w)))
print('Overlap kinetic comparison:', sum(checks.values()), 'exact checks passed')
