"""Exact checks for ordered Wilson distributions on a growing box."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

counts = Counter()


def check(name, ok):
    assert ok, name
    counts[name] += 1


def mesh():
    for j in range(1, 91):
        q = 36*3**j
        N = q*3**j
        check("side", N == 36*3**(2*j))
        check("growth", 3*(j+1) >= j+2 and (j+1)*3 <= 3**(j+1))
        offsets = sorted(set(F(x, y) for x in (-2, -1, 0, 1, 2)
                             for y in (2, 3, 5, 7, 11, 13)))
        for u, v in combinations(offsets, 2):
            d = q*(v-u)
            m = (q*v+F(1, 2))//1-(q*u+F(1, 2))//1
            check("round", abs(m-d) <= 1)
            if d >= 2:
                check("compare", d/2 <= m <= 2*d)
        for s in range(j+1):
            b = 3**(j-s)
            check("length", q == b*36*3**s)
            check("bad", F(b*q**3, q**6) == F(1, 36*3**s*q*q))
            check("contact", F(1, q**3)*F(1, q**5) == F(1, q**4)**2)
            check("field", F(q**3, q**5) == F(1, q)**2)


def edge_contacts():
    # A repeated polygon at a paired site uses one joint subdivision.
    for m in range(2, 9):
        # Ordered word from split positive edges, inverse on the last two.
        joint = Counter()
        for a, b, c, d in product(range(m), repeat=4):
            w = (a+b-c-d) % m
            reverse = (d+c-b-a) % m
            check("inverse", (w+reverse) % m == 0)
            joint[w, reverse] += 1
        check("Haar", set(joint.values()) == {m**3})
        same = F(joint[0, 0], m**4)
        check("common", same == F(1, m) and same != F(1, m)**2)


def times():
    for N in range(4, 43):
        for m in range(1, N//2+2):
            for k in range(1, min(5, m+2)):
                tied = m**k-prod(m-i for i in range(k))
                check("ties", 0 <= tied <= k*(k-1)//2*m**(k-1))
                for t in combinations(range(m), k):
                    gaps = [N+t[0]-t[-1]]+[y-x for x, y in zip(t, t[1:])]
                    check("wrap", sum(gaps) == N and 2*gaps[0] >= N)
                    d = sum(gaps[:1+(m % k)])
                    check("holder", 2*d-N >= 0 and N+(2*d-N)+2*(N-d) == 2*N)


def mul(x, y):
    a, b, c, d = x
    i, j, k, l = y
    return (a*i+b*k, a*j+b*l, c*i+d*k, c*j+d*l)


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def diag(a, b):
    return (a, 0, 0, b)


def transpose(a):
    return (a[0], a[2], a[1], a[3])


def trace(a):
    return a[0]+a[-1]


def ordered():
    mats = [(1, 2, -1, 3), (-1, 1, 0, -2), (2, 0, 1, 1), (0, -1, 1, 0)]
    eye = diag(1, 1)
    for n in range(4, 18):
        for u, v in ((1, 1), (2, 1), (1, 3)):
            T = [diag(u**j, v**j) for j in range(n+1)]
            for t in combinations(range(n//2+1), 4):
                g = [n+t[0]-t[-1]]+[y-x for x, y in zip(t, t[1:])]
                for constants in ((1, 2, -1, 1), (2, 0, -1, 1)):
                    val = eye
                    for j, M in enumerate(mats):
                        val = mul(mul(val, T[g[j]]), M)
                    rhs, c, d = prod(constants)*trace(T[n]), 1, 0
                    for j, M in enumerate(mats):
                        d += g[j]
                        err = sub(M, diag(constants[j], constants[j]))
                        tail = eye
                        for i in range(j+1, len(g)):
                            tail = mul(mul(tail, T[g[i]]), mats[i])
                        term = trace(mul(mul(T[d], err), tail))
                        # Cauchy-Schwarz with the first half density on the left.
                        l2 = trace(mul(mul(T[n], err), transpose(err)))
                        r2 = trace(mul(mul(transpose(tail), tail), T[2*d-n]))
                        check("left", term*term <= l2*r2)
                        rhs += c*term
                        c *= constants[j]
                        if c == 0:
                            break
                    check("ordered", trace(val) == rhs)


if __name__ == "__main__":
    mesh()
    edge_contacts()
    times()
    ordered()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
