"""Exact checks of the spatial replacement in the presence of spectators."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(name, flag):
    if not flag:
        raise AssertionError(name)
    counts[name] += 1


def spins(j, k):
    return range(abs(j-k), j+k+1, 2)


def cas(k):
    return F(k*(k+2), 4)


def representations():
    for d in range(33):
        s = 2 + F(d, 2)
        threshold = 32 + 8*s
        for k in range(int(threshold), int(threshold)+200):
            low = (cas(abs(k-d-4))-cas(k)-cas(d+4))/2
            val = 12 - F(4, k)*(cas(k)+low)
            check("spectator compression", val <= 10-k+2*s+4*s/k)
            check("threshold", val <= -F(k, 72))
            check("Bessel average", -val/3 >= F(k, 216))
    for k in range(0, 91, 2):
        for j in range(15):
            outputs = spins(j, k)
            check("product dimension", sum(i+1 for i in outputs) == (j+1)*(k+1))
            check("multiplicity bound", len(outputs) <= 15)
            check("parity", all((i-j)%2 == 0 for i in outputs))
            check("large added spin", k < 44 or min(outputs) >= max(k-14, 30))
    for k, j in product(range(2, 64, 2), range(0, 64, 2)):
        for u in spins(j, 2):
            check("move", k-2+u <= k+j and u % 2 == 0)
    for k in range(140):
        for beta in (1, 2, 33, 75):
            # log(1+x) >= x/(1+x) suffices.
            check("linear reserve", F(k*k, beta+k) >= F(k, 2*beta))
            check("quadratic reserve", k > beta or F(k*k, beta+k) >= F(k*k, 2*beta))


def transpose(a):
    return tuple(zip(*a))


def dot(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in transpose(b))
                 for row in a)


def diagonal(seq):
    return tuple(tuple(x if i == j else 0 for j in range(len(seq)))
                 for i, x in enumerate(seq))


def power(a, n):
    b = diagonal([1]*len(a))
    for _ in range(n):
        b = dot(b, a)
    return b


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def matrices():
    # Input spanned by slots 0,1. Output includes slots 2,3.
    # The rotation mixes the sectors but preserves the convolution.
    p = diagonal([1, 1, 0, 0, 0])
    big = diagonal([1, 1, 1, 1, 0])
    root = diagonal([2, 1, 2, 1, 4])
    k = dot(root, root)
    for r, s, z in ((3, 4, 5), (4, -3, 5), (5, 12, 13)):
        c, u = F(r, z), F(s, z)
        a = ((c, 0, u, 0, 0), (0, c, 0, -u, 0), (-u, 0, c, 0, 0),
             (0, u, 0, c, 0), (0, 0, 0, 0, 1))
        check("isometry", dot(a, transpose(a)) == diagonal([1]*5))
        check("enlarged range", dot(big, dot(a, p)) == dot(a, p) != dot(p, dot(a, p)))
        check("kinetic commutation", dot(a, root) == dot(root, a))
        for w in range(2, 6):
            f = ((w, 1, 0, 0, 0), (1, 2, 0, 0, 0), (0, 0, 3, -1, 0),
                 (0, 0, -1, w, 0), (0, 0, 0, 0, 37))
            b = dot(f, f)
            t = dot(root, dot(b, root))
            ts = dot(f, dot(k, f))
            shifted = dot(transpose(a), dot(b, a))
            check("noncommutation", dot(k, b) != dot(b, k))
            for n in (2, 3, 5, 8):
                prev = dot(p, power(t, n-1))
                mixed = trace(dot(prev, dot(transpose(a), dot(t, a))))
                check("translated order", mixed == trace(dot(
                    prev, dot(root, dot(shifted, root)))))
                state = dot(f, dot(root, dot(prev, dot(root, f))))
                check("spatial density", state == dot(p, power(ts, n)))
                left = trace(dot(p, power(t, n)))
                right = trace(dot(big, power(t, n)))
                check("Schatten comparison", 0 < mixed**n <= left**(n-1)*right)


def local_bonds():
    for n in range(2, 13):
        seen = Counter()
        for u in product(range(n+1), repeat=3):
            for i, j in ((0, 1), (1, 2), (0, 2)):
                if u[i] == n or u[j] == n:
                    continue
                for k, m in ((i, j), (j, i)):
                    seen[u, k] += 1
                    v = tuple(t+int(l == m) for l, t in enumerate(u))
                    seen[v, k] += 1
        check("incidence", max(seen.values()) == 4)
        for (u, k), count in seen.items():
            if all(u[j] not in (0, n) for j in range(3) if j != k):
                check("interior bond", count == 4)


if __name__ == "__main__":
    representations()
    matrices()
    local_bonds()
    print(dict(counts))
    print("PASS", sum(counts.values()))
