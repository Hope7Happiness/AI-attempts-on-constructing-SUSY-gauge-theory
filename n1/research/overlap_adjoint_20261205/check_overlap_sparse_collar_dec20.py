"""Exact sparse spacetime partitions, rectangular defects and spectral budgets."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

counts = Counter()


def check(label, ok):
    assert ok, label
    counts[label] += 1


def lower_power(n, power, denom):
    v = 1
    while (3*v)**denom <= n**power:
        v *= 3
    return v


def partition():
    rng = Random(2012305)
    for i in range(6, 33):
        N = 32*3**i
        V = N**4
        hi = 3**(i//2)
        cap = lower_power(N, 4, 7)
        check("cap", hi <= cap <= N//32 and cap**7 <= V < (3*cap)**7)
        check("shape", 32*hi**2 <= N <= 96*hi**2)
        for M in (1, 3, 9, 27, 81, 189):
            marks = [tuple(rng.randrange(N) for _ in range(4)) for _ in range(M)]
            intervals = sorted({p[3]//hi for p in marks})
            exterior = Counter()
            for left, right in zip([-1]+intervals, intervals+[N//hi]):
                rem = (right-left-1)*hi
                l = cap
                while l >= hi:
                    q, rem = divmod(rem, l)
                    exterior[l] += q
                    check("digits", l == cap or q <= 2)
                    l //= 3
                check("no overlap", rem == 0)
            exterior_time = sum(l*q for l, q in exterior.items())
            q0 = sum(exterior.values())
            check("tiling", exterior_time+hi*len(intervals) == N)
            check("squares", sum(l*l*q for l, q in exterior.items()) <= N*cap)
            check("stretches", q0 <= N//cap+2*i*(M+1) and q0 <= N//hi)
            check("surface outside", (q0*N**3)**7 <= (50*i)**7*V**6*M)
            check("observation", (N*N*cap)**7 <= V**6*M)
            for lo in (3, 9, 27):
                leaves = Counter({hi: len(intervals)*(N//hi**2)**3})
                groups = Counter()
                l = hi
                while l >= lo:
                    occupied = {tuple(j//(l*l) for j in p[:3])+(p[3]//l,)
                                for p in marks}
                    splits = Counter(x[3] for x in occupied)
                    if l == hi:
                        parents = Counter({v: (N//(l*l))**3 for v in intervals})
                    else:
                        parents = Counter({3*v+k: n*9**3
                                           for v, n in prev.items() for k in range(3)})
                    if l != lo:
                        leaves[l] -= len(occupied)
                        leaves[l//3] += 3**7*len(occupied)
                    groups[l] = sum(parents[t] > (splits[t] if l != lo else 0)
                                    for t in parents)
                    check("same slice", groups[l] <= N//l)
                    check("count cells", leaves[l] ==
                          sum(parents.values())-(len(occupied) if l != lo else 0))
                    check("disjoint", all(n <= (N//(l*l))**3 and n >= splits[t]
                                          for t, n in parents.items()))
                    check("width", N % (2*l*l) == 0 and N % (2*l) == 0)
                    prev = splits
                    l //= 3
                check("marked", len(occupied) <= M)
                check("spacetime", sum(n*l**7 for l, n in leaves.items()) +
                      N**3*exterior_time == V)
                check("multiset", all(n <= 96**3*M and n*l**7 <= V
                                       for l, n in leaves.items()))
                boundary = sum(n*l**6 for l, n in leaves.items())
                check("adaptive surface", boundary**7 <= (2*96**3)**7*V**6*M)
                check("weights", 2*sum(leaves) <= 3*hi)
                if M*lo**7 <= V:
                    check("last", (len(occupied)*lo**7)**7 <= lo**7*V**6*M)
                else:
                    check("whole", V**7 <= lo**7*V**6*M)
                check("copy volume", sum(n*16*l**7 for l, n in leaves.items()) +
                      8*2*exterior_time*N**3 == 16*V)


def matmul(x, y):
    return [[sum(a*b for a, b in zip(v, w)) for w in zip(*y)] for v in x]


def minus(x, y):
    return [[a-b for a, b in zip(v, w)] for v, w in zip(x, y)]


def rank(x):
    a = [list(map(F, row)) for row in x]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        for k in range(r+1, len(a)):
            if a[k][j]:
                s = a[k][j]/a[r][j]
                a[k] = [v-s*w for v, w in zip(a[k], a[r])]
        r += 1
    return r


def rectangular():
    for n in range(2, 15):
        for m in (n, n+1, n+4):
            U = [[int(i == j) for j in range(n)] for i in range(m)]
            def stencil(k):
                return [[3*int(i == j)+int(abs(i-j) == 1) for j in range(k)]
                        for i in range(k)]
            h, g = stencil(n), stencil(m)
            g[0][0] += 1
            delta = minus(matmul(g, U), matmul(U, h))
            r = rank(delta)
            check("boundary defect", r == 1+int(m > n))
            a = b = U
            span = [[] for _ in range(m)]
            for j in range(1, 8):
                a, b = matmul(g, a), matmul(b, h)
                span = [x+y for x, y in zip(span, delta)]
                err = minus(a, b)
                check("telescoping", rank([x+y for x, y in zip(span, err)]) ==
                      rank(span) <= j*r)
                delta = matmul(g, delta)
    rng = Random(305)
    for n in range(1, 50):
        for r in range(0, n+1, 3):
            a = [rng.randrange(21) for _ in range(n)]
            b = [rng.randrange(21) if i < r else x+rng.randrange(2)
                 for i, x in enumerate(a)]
            b += [rng.randrange(21) for _ in range(n+2)]
            for u in range(21):
                check("one direction", sum(x <= u for x in a) <=
                      r+sum(y <= u+1 for y in b))


def budget():
    for i in range(2, 51):
        N = 32*3**i
        V = N**4
        for l in (3, 9, 3**(i//2)):
            A, area = l**6, 3*l**4
            check("area", A+l*l*area == 4*l**6)
            actual = 3*l*(l*l-1)**2*l*l + 3*(l-1)*(l*l-1)*l**4
            check("face crossing", 0 <= 6*l**7-actual <= 12*l**6)
            for n in (1, 7, 12, N//l):
                if n*l > N:
                    continue
                for a in (1, 2, 5):
                    K = 2*a+13
                    check("disjoint image", 4*n*N**(2*a) <= N**K)
                    check("translate", N**16+1 <= 2*N**16)
                    check("thermal", 192*V <= N**8)
        x = lower_power(N, 20, 7)
        L = lower_power(N, 4, 7)
        check("count", (x*L)**7 <= V**6)
        for M in (1, 2, 13, N, N**2, V, 6*V):
            check("interpolation", min(N**2, M**4)**7 <= N**12*M**4)
            check("mark entropy power", M**7 <= 6**6*V**6*M)
    for i in range(1, 999):
        p = F(i+1, i)
        check("moments", (6*p < 7) == (i > 6))
        check("endpoint", (6*p == 7) == (i == 6))


if __name__ == "__main__":
    partition()
    rectangular()
    budget()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact checks")
