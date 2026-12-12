"""Exact finite tests for product_wick_dec12.md. Python standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
from math import factorial

totals = Counter()


def require(label, ok):
    if not ok:
        raise AssertionError(label)
    totals[label] += 1


def put(p, mask, x):
    p[mask] = p.get(mask, 0) + x
    if not p[mask]:
        del p[mask]


def mul(p, q):
    r = {}
    for x, a in p.items():
        for y, b in q.items():
            if not (x & y):
                sign = 1
                z = y
                while z:
                    low = z & -z
                    sign *= (-1)**((x // (2 * low)).bit_count())
                    z -= low
                put(r, x | y, sign * a * b)
    return r


def expnil(p):
    term = {0: F(1)}
    out = term.copy()
    for k in range(1, 30):
        term = {m: c / F(k) for m, c in mul(term, p).items()}
        if not term:
            return out
        for m, c in term.items():
            put(out, m, c)
    raise ValueError("bad nilpotence")


def substitute(poly, rows):
    result = {}
    for mask, c in poly.items():
        p = {0: c}
        for i in range(mask.bit_length()):
            if mask >> i & 1:
                p = mul(p, rows[i])
        for key, a in p.items():
            put(result, key, a)
    return result


def pair_eval(p, n):
    out = {}
    for m, c in p.items():
        if all((m >> (2 * j)) & 3 in (0, 3) for j in range(n)):
            put(out, m >> (2 * n), c)
    return out


def pair_rows(C):
    return [{1 << (2 * i): 1, **{1 << (2*j+1): -F(x, 2)
            for j, x in enumerate(row) if x}} for i, row in enumerate(C)]


def wick(C):
    @lru_cache(None)
    def pf(mask):
        if mask == 0:
            return 1
        lo = mask & -mask
        i = lo.bit_length()-1
        remaining = mask ^ lo
        ans, sign = 0, 1
        for j in range(i+1, len(C)):
            if remaining >> j & 1:
                ans += sign * C[i][j] * pf(remaining ^ (1 << j))
                sign *= -1
        return ans
    return pf


def all_moments():
    for n in range(1, 8):
        for t in range(4):
            C = [[0] * n for _ in range(n)]
            for i, j in combinations(range(n), 2):
                c = F(((i+1)*(j+2)+7*t+i*t) % 17 - 8, 3 + t)
                if t == 0 and j == n - 1:
                    c = 0
                C[i][j], C[j][i] = c, -c
            rows = pair_rows(C)
            pf = wick(C)
            for m in range(1 << n):
                res = pair_eval(substitute({m: 1}, rows), n)
                require("skew Wick", res == ({0: pf(m)} if pf(m) else {}))


def inverse(A):
    n = len(A)
    B = [[F(a) for a in row]+[F(i == j) for j in range(n)]
         for i, row in enumerate(A)]
    for i in range(n):
        k = next(k for k in range(i, n) if B[k][i])
        B[k], B[i] = B[i], B[k]
        B[i] = [x/B[i][i] for x in B[i]]
        for j in range(n):
            if i != j:
                B[j] = [x - B[j][i]*y for x, y in zip(B[j], B[i])]
    return [r[n:] for r in B]


def full_shift():
    # Four integrated generators followed by six external generators.
    n, h = 4, 6
    for s in (-1, 1):
        A = [[0, 2, 1, 3], [-2, 0, 4, -3], [-1, -4, 0, 5], [-3, 3, -5, 0]]
        G = [[-s*x for x in row] for row in inverse(A)]
        weight = expnil({(1 << i) | (1 << j): s*A[i][j]
                         for i, j in combinations(range(n), 2)})
        norm = weight[(1 << n)-1]
        def direct(p):
            return {m >> n: c/norm for m, c in mul(weight, p).items()
                    if (m+1) % (1 << n) == 0}
        arows = [{1 << i: 1} for i in range(n + h)]
        brows = pair_rows(G)+[{1 << (2*n+i): 1} for i in range(h)]
        for i in range(n):
            for j in range(h):
                z = F((3*i+5*j+1) % 7 - 3, 3)
                put(arows[i], 1 << (n+j), z)
                put(brows[i], 1 << (2*n+j), z)
        poly = expnil({15: F(3, 17), 39: F(-1, 5), 113: F(2, 13),
                       258: F(1, 5), 780: F(1, 3), 51: F(-2, 19),
                       48: F(2, 7), 960: F(1, 4)})
        for test in [poly] + [{m: 1} for m in range(1 << n)]:
            a = direct(substitute(test, arows))
            b = pair_eval(substitute(test, brows), n)
            for m in range(1 << h):
                require("shifted Berezin", a.get(m, 0) == b.get(m, 0))
            require("exterior dimension", a == b)


def graphs():
    # The signed sum per tree and the connected log for a complete graph.
    for n in range(1, 7):
        edges = list(combinations(range(n), 2))
        signed, count = Counter(), Counter()
        for mask in range(1 << len(edges)):
            parts = list(range(n))
            tree = 0
            for i, (x, y) in enumerate(edges):
                if mask >> i & 1 and parts[x] != parts[y]:
                    tree |= 1 << i
                    parts = [parts[x] if z == parts[y] else z for z in parts]
            if len(set(parts)) == 1:
                signed[tree] += (-1)**mask.bit_count()
                count[tree] += 1
        for t, x in signed.items():
            require("tree cancellation", abs(x) == (count[t] == 1))
        require("connected log", sum(signed.values()) == (-1)**(n-1)*factorial(n-1))
        require("tree count", len(signed) == (1 if n == 1 else n**(n-2)))


def powers():
    def mm(A, B):
        return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
    def add(A, B):
        return [[x+y for x, y in zip(r, s)] for r, s in zip(A, B)]
    def neg(A):
        return [[-x for x in r] for r in A]
    I = [[1, 0], [0, 1]]
    E = [[F(2, 5), F(-1, 3)], [F(1, 6), F(-2, 7)]]
    R = [[F(2, 5), F(-1, 3)], [0, F(-2, 7)]]
    require("noncommuting", mm(R, E) != mm(E, R))
    for q in range(1, 18):
        power = [I]
        short = [I]
        pre = tail = [[0]*2 for _ in I]
        for _ in range(q):
            pre = add(pre, power[-1])
            power.append(mm(power[-1], E))
            short.append(mm(short[-1], R))
        for i in range(q):
            tail = add(tail, mm(mm(power[i], add(E, neg(R))), short[q-1-i]))
        require("ordered tail", add(short[q], tail) == power[q])
        require("grouped inverse", mm(pre, inverse(add(I, neg(power[q]))))
                == inverse(add(I, neg(E))))


if __name__ == "__main__":
    all_moments()
    full_shift()
    graphs()
    powers()
    print("product Wick", dict(totals), "total", sum(totals.values()))
