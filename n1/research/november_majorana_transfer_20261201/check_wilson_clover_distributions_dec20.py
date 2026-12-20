"""Exact finite checks of ordered subtraction, endpoint hits, and thermal budgets."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, isqrt
from random import Random

counts = Counter()


def check(tag, ok):
    assert ok, tag
    counts[tag] += 1


def sign(seq):
    return (-1)**sum(x > y for x, y in combinations(seq, 2))


def wedge(x, y):
    out = Counter()
    for i, u in x.items():
        for j, v in y.items():
            if i & j:
                continue
            switches = sum((j & (bit-1)).bit_count() for bit in
                           (1 << k for k in range(i.bit_length())) if bit & i)
            out[i | j] += (-1)**switches*u*v
    return {i: v for i, v in out.items() if v}


def row(x, m):
    return tuple(sum(a*b for a, b in zip(x, y)) for y in zip(*m))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def contacts():
    # Integrate the actual ordered word against exp(-lambda^t A lambda/2)
    # by exterior multiplication, retaining the common oriented top coefficient.
    random = Random(270020)
    d = 6
    inv = [tuple(((-1)**(i+1))*(j == i ^ 1) for j in range(d)) for i in range(d)]
    singular_survivors = 0
    for rank in (0, 2, 4, 6):
        for case in range(12):
            # Unit lower triangular change of basis preserves every stated rank.
            m = [[(random.randrange(-2, 3) if i > j else int(i == j))
                  for j in range(d)] for i in range(d)]
            A = [[sum((k+1)*(m[k][i]*m[k+1][j]-m[k+1][i]*m[k][j])
                      for k in range(0, rank, 2))
                  for j in range(d)] for i in range(d)]
            D = [row(x, A) for x in inv]
            exp = {0: 1}
            for i, j in combinations(range(d), 2):
                exp = wedge(exp, {0: 1, (1 << i) | (1 << j): -A[i][j]})
            check("vacuum", (exp.get(63, 0) == 0) == (rank < 6))
            x = [tuple(random.randrange(-3, 4) for _ in range(d)) for _ in range(4)]
            y = [tuple(random.randrange(-3, 4) for _ in range(d)) for _ in range(6)]
            if case == 0:
                y = [tuple(int(j == i) for j in range(d)) for i in range(d)]
            eq = [row(t, D) for t in x]
            ee = [[dot(row(z, inv), t) for t in x] for z in eq]
            mixed = [[dot(row(z, inv), t) for t in y] for z in x]
            check("skew", all(ee[i][j] == -ee[j][i] for i in range(4) for j in range(4)))

            @lru_cache(None)
            def bare(I, J):
                word = exp
                for v in [eq[i] for i in I]+[y[j] for j in J]:
                    word = wedge(word, {1 << i: v[i] for i in range(d) if v[i]})
                return word.get(63, 0)

            def subtract(I, J, keep=()):
                if not I:
                    return bare(keep, J)
                ans = subtract(I[1:], J, keep+(I[0],))
                for s in range(1, len(I)):
                    ans -= (-1)**(s-1)*ee[I[0]][I[s]]*subtract(I[1:s]+I[s+1:], J, keep)
                return ans

            for k, l in product(range(5), range(7)):
                I, J = tuple(range(k)), tuple(range(l))
                expected = 0
                for pick in permutations(J, k):
                    rest = tuple(t for t in J if t not in pick)
                    c = (-1)**(k*(k-1)//2)*sign(pick+rest)
                    for i, j in enumerate(pick):
                        c *= mixed[i][j]
                    expected += c*bare((), rest)
                check("ordered", subtract(I, J) == expected)
                if k > l or (l-k) % 2:
                    check("zero", expected == 0)
                if rank < d and k and expected:
                    singular_survivors += 1
    check("saturated", singular_survivors > 0)
    print("Nonzero mixed readings at singular matrices", singular_survivors)


def rotations():
    # Proper signed axis rotations already annihilate each adjoint singleton.
    rotations = [(p, s) for p in permutations(range(3))
                 for s in product((-1, 1), repeat=3)
                 if sign(p)*s[0]*s[1]*s[2] == 1]
    for x in product(range(-3, 4), repeat=3):
        orbit = [tuple(s[i]*x[p[i]] for i in range(3)) for p, s in rotations]
        for i in range(3):
            check("singleton", sum(y[i] for y in orbit) == 0)
            for j in range(3):
                check("metric", sum(y[i]*y[j] for y in orbit) == 8*(i == j)*dot(x, x))
    for n in range(2, 32):
        v = [[(i*t+1) % 7-3 for i in range(n)] for t in range(1, 6)]
        for r in range(2, 6):
            for delta in range(n):
                z = [abs(v[0][i]*v[1][(i+delta) % n]) for i in range(n)]
                limit = dot(v[0], v[0])*dot(v[1], v[1])
                for f in v[2:r]:
                    z = [x*abs(y) for x, y in zip(z, f)]
                    limit *= max(map(abs, f))**2
                check("translated", sum(z)**2 <= limit)


def times():
    for q in range(1, 121):
        b = isqrt(q)
        check("radical", b*b <= q < (b+1)**2)
        for n in range(2, 9):
            # Ordered n-tuples of a line with all successive gaps > b.
            M = 2*q+1
            far = 1
            for i in range(n):
                far *= max(0, M-(n-1)*b-i)
            check("close", 0 <= M**n-far <= comb(n, 2)*M**(n-1)*(2*b+1))
            if q < 5 and n <= 4:
                exact = sum(all(abs(i-j) > b for i, j in combinations(p, 2))
                            for p in product(range(M), repeat=n))
                check("enumeration", exact == far)
    for N in range(12, 190):
        for dist in range(3, N//2+1):
            left, right = N-dist-3, dist-3
            check("width", left+right+6 == N)
            for v in (0, min(right, N//3)):
                check("gap", 0 <= N-6-v <= 2*left and 0 <= v <= 2*right)
                check("holder", F(1, 2)+F(2*left-N+6+v, 2*N)+
                      F(2*right-v, 2*N)+F(3, N) == 1)


def mm(x, y):
    return [[dot(r, c) for c in zip(*y)] for r in x]


def minus(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]


def hits():
    for n in range(2, 13):
        D = [[(i-j)*(1+(i*j) % 4) for j in range(n)] for i in range(n)]
        for k in range(1, 13):
            K = [[(i+j+k)**2 % 13 for i in range(n)] for j in range(n)]
            B = [[int(i == j)*((i+k)**2 % 17) for j in range(n)] for i in range(n)]
            direct = mm(mm(K, list(zip(*D))), B)
            hit = minus(mm(D, B), mm(B, D))
            passed = mm(mm(K, B), D)
            both = minus([[-x for x in z] for z in passed], mm(K, hit))
            check("endpoint", direct == both)
            check("local", all(hit[i][j] == (B[j][j]-B[i][i])*D[i][j]
                               for i, j in product(range(n), repeat=2)))


if __name__ == "__main__":
    contacts()
    rotations()
    times()
    hits()
    print("Wilson clover distributions", dict(counts))
    print("PASS", sum(counts.values()), "exact checks")
