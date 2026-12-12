"""Exact finite checks on both canonical color triplets and a static triplet."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb

counts = Counter()


def ok(k, test):
    assert test, k
    counts[k] += 1


def car(mask, i, create):
    if bool(mask >> i & 1) == create:
        return None
    return mask ^ (1 << i), (-1)**((mask & ((1 << i)-1)).bit_count())


def parity(p):
    return (-1)**sum(p[i] > p[j] for i, j in combinations(range(len(p)), 2))


def reduced(row):
    return {a: b for a, b in row.items() if b}


def row_at(mode, mask):
    return car(mask, mode, not bool(mask >> mode & 1))


def clifford():
    for z in range(64):
        for i, j in product(range(6), repeat=2):
            x, a = row_at(i, z)
            y, b = row_at(j, z)
            m, c = row_at(j, x)
            n, d = row_at(i, y)
            ok('Clifford signs', m == n and a*c+b*d == 2*int(i == j))
        for alpha in range(2):
            ok('isometry', sum(row_at(i+3*alpha, z)[1]**2 for i in range(3)) == 3)
        for p in permutations(range(3)):
            # A signed permutation of determinant one, on both triplets.
            def act(t):
                seq = [3*(i//3)+p[i % 3] for i in range(6) if t >> i & 1]
                return sum(1 << i for i in seq), parity(seq)*parity(p)**len(seq)
            w, g = act(z)
            for i in range(6):
                x, a = row_at(i, z)
                y, b = act(x)
                t, h = row_at(3*(i//3)+p[i % 3], w)
                ok('equivariant CAR', y == t and a*b == parity(p)*g*h)


def gram():
    # Columns in the 192-dimensional charged space. Compute from four contraction
    # maps and independently from the two epsilon tensors in the spin identity.
    matrix = {}
    for j, z in product(range(3), range(64)):
        a = defaultdict(int)
        b = defaultdict(int)
        b[j, z] = 2
        for alpha in range(2):
            for positive in (True, False):
                first = car(z, j+3*alpha, positive)
                if first is None:
                    continue
                for i in range(3):
                    last = car(first[0], i+3*alpha, not positive)
                    if last is not None:
                        a[i, last[0]] += first[1]*last[1]
            for k, i, jj in permutations(range(3)):
                if jj != j:
                    continue
                for kk, l, n in permutations(range(3)):
                    if kk != k:
                        continue
                    first = car(z, n+3*alpha, False)
                    if first is None:
                        continue
                    last = car(first[0], l+3*alpha, True)
                    if last is not None:
                        b[i, last[0]] += (first[1]*last[1]*parity((k, i, j))
                                          * parity((k, l, n)))
        ok('two generators', reduced(a) == reduced(b))
        matrix[j, z] = reduced(a)
    # 2 I - J_A.J_F has integer spectrum 0,1,2,3,4,5. Project exactly to zero.
    def apply(v):
        out = defaultdict(int)
        for i, w in v.items():
            for j, q in matrix[i].items():
                out[j] += q*w
        return reduced(out)
    dim = 0
    for j in matrix:
        v = {j: 1}
        for l in range(1, 6):
            tmp = defaultdict(int, apply(v))
            for i, t in v.items():
                tmp[i] -= l*t
            v = reduced(tmp)
        ok('kernel polynomial', not apply(v))
        dim -= F(v.get(j, 0), 120)
    ok('spin-three dimension', dim == 4*7)


def spin_sums():
    for n in range(1, 22):
        for j in range(2*n+1):
            for q in range(2*n+1):
                target = abs(q-j)
                ok('output irrep', target <= 2*n and abs(j-target) <= q <= j+target)
        for q in range(2*n+1):
            for l in range(abs(q-1), q+2):
                x = 2*n-F(l*(l+1)-2-q*(q+1), 2)
                ok('only maximal', x == 0 if l == 2*n+1 else x >= 1)
    for n in range(1, 8):
        for s in range(1, 10):
            # Ordered placements of inverse-stencil powers with total budget n.
            ways = [1]+[0]*n
            for _ in range(s):
                ways = [sum(ways[:i+1]) for i in range(n+1)]
            ok('degree count', sum(ways) == comb(n+s, s) <= 2**(n+s))


def charged_trace():
    for p, q in ((3, 4), (5, 12), (8, 15)):
        r = p*p+q*q
        weights = [[F(p*p, r), F(q*q, r)], [F(q*q, r), F(p*p, r)]]
        for a, b, x, y in product(range(1, 5), repeat=4):
            old, new = [a, b], [x, y]
            for m in range(3, 9):
                z = a**m+b**m
                w = x**m+y**m
                vals = [sum(old[i]**(m-d)*new[j]**d*weights[i][j]
                            for i, j in product(range(2), repeat=2))/z
                        for d in range(m+1)]
                ok('zero duration', vals[0] == 1)
                for d in range(1, m+1):
                    ok('charged Jensen', F(1, 4)**d <= vals[1]**d <= vals[d])
                    ok('charged Holder', vals[d]**m <= min(F(w, z)**d,
                                                           4**m*F(w, z)**(d-1)))


if __name__ == '__main__':
    clifford()
    gram()
    spin_sums()
    charged_trace()
    print(dict(counts))
    print(sum(counts.values()), 'exact finite checks passed')
