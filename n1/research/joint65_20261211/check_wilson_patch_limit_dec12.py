"""Exact ordered differential recursion vs. direct Gaussian Wick tests."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, factorial

checks = Counter()


def check(key, test):
    assert test, key
    checks[key] += 1


# Operators in normal order, keyed by (powers of A, powers of partial).
I = {(0, 0): Q(1)}
A = {(1, 0): Q(1)}
D = {(0, 1): Q(1)}


def add(*terms):
    ans = Counter()
    for t in terms:
        ans.update(t)
    return {k: x for k, x in ans.items() if x}


def scale(c, p):
    return {k: c*x for k, x in p.items() if c*x}


def mul(p, q):
    ans = Counter()
    for (a, d), v in p.items():
        for (b, e), w in q.items():
            for i in range(min(b, d)+1):
                ans[a+b-i, d+e-i] += v*w*comb(d, i)*comb(b, i)*factorial(i)
    return {k: x for k, x in ans.items() if x}


def power(p, n):
    q = I
    for _ in range(n):
        q = mul(q, p)
    return q


def replace(p, x, d):
    return add(*(scale(c, mul(power(x, i), power(d, j))) for (i, j), c in p.items()))


def kinetic(p):
    lap = mul(D, D)
    out, term, n = p, p, 0
    while term:
        n += 1
        term = scale(Q(-1, 2*n), add(mul(lap, term), scale(-1, mul(term, lap))))
        out = add(out, term)
    return out


def crossing(p, h):
    return add(*(scale((-1)**j*comb(h, j),
                       mul(kinetic(mul(p, power(A, h-j))), power(A, j)))
                 for j in range(h+1)))


def micro():
    for a, d in product(range(9), range(6)):
        p = {(a, d): Q(1)}
        check("commutator exponential", kinetic(p) == replace(p, add(A, scale(-1, D)), D))
    check("orientation", crossing(I, 1) == scale(-1, D))
    check("double hit", crossing(I, 2) == add(I, mul(D, D)))
    for h in range(2, 9):
        check("repeated hits", crossing(I, h) ==
              add(mul(scale(-1, D), crossing(I, h-1)), scale(h-1, crossing(I, h-2))))


def evaluate(p, h, u):
    # Conjugate first by v^{1/2} and then apply to the top wavefunction.
    q = replace(p, A, add(D, scale((u-h)/2, A)))
    ans, moment = Q(0), Q(1)
    for i in range(0, max((a for a, _ in q), default=0)+1, 2):
        ans += q.get((i, 0), 0)*moment
        moment *= Q(i+1)/h
    return ans


def oscillator(r):
    h, u = r-1/r, r+1/r-2
    check("ground", u+2*(u+h)/(2+u+h) == h)

    def cov(i, j):
        return r**(-abs(i-j))/h

    # Independent direct Gaussian pairs on A(t), A(t)-A(t+1).
    def pair(i, j):
        return sum((-1)**(a+b)*cov(i//2+a, j//2+b)
                   for a in range(1+i % 2) for b in range(1+j % 2))

    @lru_cache(None)
    def direct(w):
        if not w:
            return Q(1)
        return sum(pair(w[0], w[j])*direct(w[1:j]+w[j+1:]) for j in range(1, len(w)))

    @lru_cache(None)
    def collapse(w):
        if len(w) == 1:
            return power(A, w[0])
        R = crossing(collapse(w[:-2]), w[-2])
        return mul(replace(R, A, add(D, scale(-u, A))), power(A, w[-1]))

    for w in product(range(4), range(5), range(4), range(4), range(3)):
        if sum(w) > 7:
            continue
        letters = tuple(i for i, n in enumerate(w) for _ in range(n))
        check("two gaps", evaluate(collapse(w), h, u) == direct(letters))
    for w in product(range(2), repeat=7):
        letters = tuple(i for i, n in enumerate(w) if n)
        check("three gaps", evaluate(collapse(w), h, u) == direct(letters))
    collapse.cache_clear()
    direct.cache_clear()


def adj(a):
    return tuple(tuple(x.conjugate() for x in row) for row in zip(*a))


def mm(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(r, c)) for c in zip(*b)) for r in a)


def projection():
    # Small Gaussian integers. Clear denominators before comparing matrices.
    for *z, t in product((0, -1+1j, -2, -1-1j), repeat=4):
        if not t:
            continue
        y = z+[t]
        C = tuple(tuple(y[i]*(k == j)-y[j]*(k == i) for k in range(4))
                  for i in range(4) for j in range(i+1, 4))
        R = tuple(row[:3] for row in C)
        b = t*t.conjugate()
        a = sum(u*u.conjugate() for u in z)
        # (R*R)^-1=(b I+zz*)/[b(a+b)].
        M = tuple(tuple((i == j)*b+z[i]*z[j].conjugate() for j in range(3))
                  for i in range(3))
        L = mm(mm(R, M), adj(R))
        H = mm(C, adj(C))
        check("full range", all(L[i][j] == b*H[i][j] for i, j in product(range(6), repeat=2)))
        check("pure temporal gradient", all(sum(row[i]*y[i] for i in range(4)) == 0
                                            for row in C))


if __name__ == "__main__":
    micro()
    for r in (Q(2), Q(5, 3), Q(9, 2)):
        oscillator(r)
    projection()
    print(dict(checks))
    print("Total", sum(checks.values()))
