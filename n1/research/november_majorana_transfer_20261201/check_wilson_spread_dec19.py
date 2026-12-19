"""Finite diagnostics for the Wilson spread-current proof, Issue #270.

Operator Li Botao. OpenAI Codex GPT-6 /root. All arithmetic is exact.
No numerical gauge integration or limiting inequality is inferred.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod


hits = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError((label, hits[label]))
    hits[label] += 1


def slabs():
    for N in range(36, 321):
        n = 2 * (N // 8)
        r = N-4*n
        intervals = [5]*r + [4]*(n-r)
        starts = [0]
        for width in intervals:
            starts.append(starts[-1]+width)
        check("period", n % 2 == 0 and starts[-1] == N)
        offsets = {(x+1+t) % N for x in starts[:-1] for t in range(5)}
        check("cover", offsets == set(range(N)))
        owners = Counter(x for a, b in zip(starts, starts[1:]) for x in range(a, b))
        check("boundary", owners == Counter(range(N)))
        # A cut insertion is assigned to one slab. Its reflected partner
        # at the shared cut is counted too, including the cyclic corner.
        for w in set(intervals):
            boundary = Counter((j*w + (w if j % 2 else 0)) % (w*n) for j in range(n))
            check("boundary copies", sum(boundary.values()) == n
                  and set(boundary.values()) == {2})
            marks = {(j*w + (w-1 if j % 2 else 1)) % (w*n) for j in range(n)}
            check("parallel neighbor", len(marks) == n
                  and all((x+1) % (n*w) not in marks for x in marks))
        repl = sum(N*n**3*prod(ds)*prod(intervals.count(d) for d in ds)
                   for ds in product(set(intervals), repeat=3))
        check("volume", repl == N**4*n**3)
        for k in (1, N, N*N, 6*N**3, 12*N**3):
            t = F(1, 1+F(k, N*N))
            check("two ends", 2*t*k/N**2 <= 2 and N*N*(2*t*k/N**2) <= 2*k)
    for w in product(range(5), repeat=5):
        sets = [sum(x >= j for x in w) for j in range(1, max(w)+1)]
        check("level sets", sum(sets) == sum(w))
    check("incidence", 6*48+2*12*2*2 <= 2000 and 2*(2*6+2*12) == 72)


# Partitions are intersections of ordered sublists. Using left and right
# matrix multiplications gives jets that depend on the order within blocks.
one = (1, 0, 0, 1)
zero = (0, 0, 0, 0)


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(x, a):
    return tuple(a*y for y in x)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def inv(x):
    a, b, c, d = x
    return scale((d, -b, -c, a), F(1, a*d-b*c))


def chain(xs):
    value = one
    for x in xs:
        value = mul(value, x)
    return value


def comm(x, y):
    return add(mul(x, y), scale(mul(y, x), -1))


mats = ((1, 2, 0, 1), (2, 0, 1, -1), (0, -2, 1, 3))


@cache
def partitions(labels):
    if not labels:
        return ((),)
    i = labels[0]
    out = []
    for p in partitions(labels[1:]):
        out.append(((i,),)+p)
        for j, block in enumerate(p):
            out.append(p[:j]+((i,)+block,)+p[j+1:])
    return tuple(out)


@cache
def log_jet(word):
    x = chain(mats[j] for j in word)
    return x[0]+2*x[2]-x[3]


@cache
def exp_jet(word):
    return sum(prod(log_jet(tuple(word[j] for j in block)) for block in p)
               for p in partitions(tuple(range(len(word)))))


def partition_inverse():
    check("ordered inputs", log_jet((0, 1)) != log_jet((1, 0)))
    for n in range(9):
        collections = [(tuple(b for b in q if len(b) >= 2),
                        tuple(sorted(b[0] for b in q if len(b) == 1)))
                       for q in partitions(tuple(range(n)))]
        check("collections", len(set(collections)) == len(collections))
        words = product(range(3), repeat=n) if n <= 5 else (
            tuple((i*i+seed*i+seed) % 3 for i in range(n)) for seed in range(3))
        for word in words:
            value = sum((-1)**len(bs)*exp_jet(tuple(word[j] for j in rest))
                        *prod(log_jet(tuple(word[j] for j in b)) for b in bs)
                        for bs, rest in collections)
            check("inverse", value == prod(log_jet((j,)) for j in word))
    # d_U=partial_U/2, d_V=partial_V/2. Restore every Gaussian contact.
    for u, v in product((-2, 0, 3), repeat=2):
        x = F(v-u, 2)
        jet = [F(1), x]
        for r in range(1, 9):
            jet.append(x*jet[-1] - F(r, 4)*jet[-2])
        for n in range(9):
            for b in range(n+1):
                restored = sum(F(factorial(n), factorial(n-2*j)*factorial(j)*8**j)
                               *jet[n-2*j] for j in range(n//2+1))
                check("shared Gaussian leaves", (-1)**b*restored == x**(n-b)*(-x)**b)


def sort_pairs():
    for n in range(6):
        for w in product(mats, repeat=n):
            for x in mats:
                out = mul(x, chain(w))
                for j in range(n):
                    out = add(out, chain(w[:j]+(comm(w[j], x),)+w[j+1:]))
                check("insertion", out == mul(chain(w), x))
    # Canonical annihilators on two endpoints. The sign is the parity of
    # occupied modes in lower positions. All 12 modes are available.
    def act(state, i, creator):
        occupied = (state >> i) & 1
        if occupied == creator:
            return 0, state
        return (-1)**((state & ((1 << i)-1)).bit_count()), state ^ (1 << i)
    for creator in (0, 1):
        for h in range(13):
            for sites in combinations(range(12), h):
                x = 0 if creator else (1 << 12)-1
                sign = 1
                for i in sites:
                    a, x = act(x, i, creator)
                    sign *= a
                check("nonzero list", abs(sign) == 1)
                for i in sites:
                    check("repetition", act(x, i, creator)[0] == 0)
    for r in range(151):
        check("order", (1+r)**r <= 6**r*factorial(r))
        for c in range(r+1):
            check("count split", factorial(c)*factorial(r-c) <= factorial(r))


def transport():
    for L, B in product(((3, 1, 1, 2), (2, -1, -1, 4)), ((4, 1, 1, 2), (2, 0, 0, 1))):
        T = chain((L, B, L))
        for n in (1, 2, 3, 4):
            for labels in product(range(len(mats)), repeat=n):
                xs = tuple(mats[i] for i in labels)
                # Deliberately imperfect, non-multiplicative replacements.
                ps = tuple(add(x, scale(one, F(i+1, 7))) for i, x in enumerate(xs))
                a = tuple(chain((inv(L), x, L)) for x in xs)
                b = tuple(chain((L, p, inv(L))) for p in ps)
                check("pure products", chain(a) == chain((inv(L), chain(xs), L))
                      and chain(b) == chain((L, chain(ps), inv(L))))
                E = zero
                for i in range(n):
                    E = add(E, chain(a[:i]+(add(a[i], scale(b[i], -1)),)+b[i+1:]))
                check("mixed telescoping", add(chain(b), E) == chain(a))
                y = mats[-1]
                M = lambda x: scale(chain((L, B, x, L)), F(1, 11))
                rhs = mul(scale(T, F(1, 11)),
                          add(M(chain((inv(B), chain(ps), B, y))), mul(E, M(y))))
                check("absorption", rhs == mul(M(chain(xs)), M(y)))
                if n == 1:
                    check("noncommuting", mul(L, xs[0]) != mul(xs[0], L))


def matchings(xs):
    if not xs:
        yield ()
        return
    for j in range(1, len(xs)):
        for p in matchings(xs[1:j]+xs[j+1:]):
            yield ((xs[0], xs[j]),) + p


def matching_sign(p):
    return (-1)**sum(a < c < b < d or c < a < d < b
                     for (a, b), (c, d) in combinations(p, 2))


def times():
    for n in (2, 4, 6, 8):
        all_pairs = list(matchings(tuple(range(n))))
        check("pair count", len(all_pairs)*2**(n//2)*factorial(n//2) == factorial(n))
        for ts in combinations_with_replacement((0, 1, 3, 6, 9), n):
            gaps = [b-a for a, b in zip(ts, ts[1:]+(ts[0]+11,))]
            D = min(sum(gaps[::2]), sum(gaps[1::2]))
            costs = [sum(min(abs(ts[i]-ts[j]), 11-abs(ts[i]-ts[j])) for i, j in p)
                     for p in all_pairs]
            n_ok = sum(cost <= D for cost in costs)
            check("ties", n_ok**2 * 2**n >= prod(factorial(c) for c in Counter(ts).values()))
            check("blank parity", min(sum(max(0, x-3) for x in gaps[j::2])
                                      for j in range(2)) >= D-3*n//2)
        # Surviving equal matchings have only length-two cycles.
        for p, q in product(all_pairs, repeat=2):
            shared = set(p).intersection(q)
            check("Pfaffian cycles", (p == q and 2*len(shared) == n)
                  or (p != q and 2*len(shared) <= n-4))
            if p == q:
                a = lambda i, j: 2*i-j
                b = lambda i, j: 1+i+j
                both = prod(a(i, j) for i, j in p)*prod(b(i, j) for i, j in q)
                check("Pfaffian signs", both*matching_sign(q) ==
                      prod(a(i, j)*b(i, j) for i, j in p)*matching_sign(p))
    for N in range(36, 155):
        for k in range(2, 10):
            theta = F(1, 4*k)
            for s in (1, 3, 5):
                for b in (1, N//7, N//3, N//2):
                    v = min(b, N//3)
                    left = theta*F(N-2*s-v, 2*N)
                    right = theta*F(v, 2*N)
                    check("asymmetric powers", 0 <= left <= F(3, 8*k)
                          and 0 <= right <= F(3*b, 4*N)
                          and F(s, N)+left+right == (1-theta)*F(s, N)+theta/2)
    for t in range(1, 10):
        for i, j in product(range(1, 6), repeat=2):
            r = F(j, i)
            check("spectral weights", F(i**t, i**t+j**t) == 1/(1+r**t))


if __name__ == "__main__":
    slabs()
    partition_inverse()
    sort_pairs()
    transport()
    times()
    for name, number in sorted(hits.items()):
        print(name, number)
    print(sum(hits.values()), "exact checks passed")

