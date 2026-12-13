"""Exact tests of the child geometry, matrix moment and iteration."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

count = 0


def check(ok):
    global count
    assert ok
    count += 1


def path(root, offset, unit=1):
    x = list(root)
    for i, t in enumerate(offset):
        for _ in range(t*unit):
            yield tuple(x), i
            x[i] += 1


def tree(root, offset, width):
    x = list(root)
    while width > 1:
        width //= 3
        digit = [(a//width) % 3 for a in offset]
        yield from path(x, digit, width)
        x = [a+b*width for a, b in zip(x, digit)]


origin = (0,)*4
children = list(product(range(3), repeat=4))
for Y, Z in product(children, repeat=2):
    if Y == Z:
        continue
    mu = next(i for i in range(4) if Y[i] != Z[i])
    if Y[mu] > Z[mu]:
        Y, Z = Z, Y
    ell = 9
    high = list(path(origin, Z, ell))
    low = list(path(origin, Y, ell))
    word = [(x, d) for x, d in high if d == mu and x[d]//ell == Y[d]]
    check(len(word) == ell and len(set(word)) == ell)
    check(not set(word).intersection(low))
    check(all(high.count(link) == 1 for link in word))
    check(all(x[mu] % ell == j for j, (x, _) in enumerate(word)))


def translated(pos, shift, n):
    return tuple((x+t) % n for x, t in zip(pos, shift))


rng = Random(305)
for ell in (3, 9, 27):
    b = 3*ell
    n = 4*b
    for mu in range(4):
        for L in [1, max(1, ell//4), ell-1]:
            Y = list(rng.choice(children))
            Z = list(rng.choice(children))
            Y[mu] = rng.randrange(2)
            Z[mu] = rng.randrange(Y[mu]+1, 3)
            word = [x for x, d in path(origin, Z, ell) if d == mu and x[d]//ell == Y[d]]
            shifts = list(product(*[[0] if d == mu else range(0, ell, 3) for d in range(4)]))
            start = tuple(n-rng.randrange(1, b) for _ in range(4))
            selected = set()
            for offset in shifts:
                tr = translated(start, offset, n)
                selected.update(translated(x, tr, n) for x in word[-L:])
            check(len(selected) == (ell//3)**3*L)
            for x in selected:
                check(all(translated(x, tuple(int(i == j) for i in range(4)), n)
                          not in selected for j in range(4) if j != mu))
            for _ in range(140):
                parent = tuple(rng.choice([0, 0, 0, b, n-b]) for _ in range(4))
                tr = translated(translated(start, rng.choice(shifts), n), parent, n)
                for W in [Y, Z]:
                    disp = [rng.randrange(ell) for _ in range(4)]
                    if W == Y:
                        disp[mu] = rng.randrange(ell-L)
                    root = tuple(i*ell for i in W)
                    hops = list(tree(root, disp, ell))
                    check(len(hops) == sum(disp))
                    check(all(translated(x, tr, n) not in selected for x, d in hops if d == mu))
            for l0 in range(1, ell+1):
                parts = [range(l0)]
                t = l0
                while t < ell:
                    parts.append(range(t, min(2*t, ell)))
                    t *= 2
                check([x for piece in parts for x in piece] == list(range(ell)))
                check(sum(Q(len(piece), ell) for piece in parts) == 1)

# Each translated parent meets at most two parents per axis.
for period in (2, 3, 4, 8):
    for b in (3, 9, 27):
        for x in range(period*b):
            check(len({((x+j) % (period*b))//b for j in range(b)}) <= 2)

# Multiplicity count for independent uniform choices of shifts.
for p in range(2, 8):
    for q in range(1, 4):
        hist = Counter()
        for tup in product(range(p), repeat=2*q):
            c = Counter(tup)
            k = list(c.values()).count(1)
            repeats = len(tup)-len(c)
            check(2*repeats >= 2*q-k)
            hist[k] += 1
        for k0 in range(1, 2*q+1):
            g = sum(v for k, v in hist.items() if k < k0)
            if 2*q < p:
                check(Q(g, p**(2*q))**2 <= 2**(4*q)*Q(2*q, p)**(2*q-k0))

# Moment support in a direct noncommutative expansion. The four
# rotations have zero mean. Insert a cyclic permutation after each of
# the first three rotations. A singleton shift kills the entire trace.
rot = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]


def trace(words, spin):
    return sum(prod(spin[s][(i+j) % 3] for j, s in enumerate(words)) for i in range(3))


for words in product(range(4), repeat=4):
    if 1 not in Counter(words).values():
        continue
    for t in set(words):
        if words.count(t) == 1:
            spin = [rng.choice(rot) for _ in range(4)]
            check(sum(trace(words, spin[:t]+[g]+spin[t+1:]) for g in rot) == 0)

for n, ell in product((32, 96, 288), (9, 27, 81, 243)):
    for L in range(1, ell+1):
        p = (ell//3)**3
        check(Q((3*n*ell)**4, p*L) == 27*3**4*n**4*Q(ell, L))
    for a in range(20):
        check(Q((n*3**a)**2, 3**(4*a)) == Q(n*n, 3**(2*a)))
check(2*Q(1, 440) == Q(1, 220))
check(1+Q(1, 220) == Q(221, 220))
print(f"{count} exact assertions")
