"""Exact nonlocal restoration, marked cycles and open paths."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod
import sympy as s

count = 0


def check(ok):
    global count
    assert ok
    count += 1


def parity(a):
    return (-1)**sum(x > y for i, x in enumerate(a) for y in a[i+1:])


def flat(M):
    return tuple(x for e in M for x in e)


def even_subsets(S):
    for length in range(0, len(S)+1, 2):
        yield from combinations(S, length)


@lru_cache(None)
def pairings(S):
    if not S:
        return ((),)
    return tuple(((S[0], S[j]),)+rest for j in range(1, len(S))
                 for rest in pairings(S[1:j]+S[j+1:]))


def entry(A, M):
    return prod(A[i][j] for i, j in M)


def pf(A, S):
    return sum(parity(flat(M))*entry(A, M) for M in pairings(S))


def components(S, M, W):
    parent = {i: i for i in S}
    for i, j in M+W:
        a, b = parent[i], parent[j]
        for k in S:
            if parent[k] == b:
                parent[k] = a
    return [tuple(i for i in S if parent[i] == a) for a in sorted(set(parent.values()))]


def sub(M, C):
    return tuple(e for e in M if e[0] in C)


def signed_weight(K, G, M, W, ext=()):
    return (parity(ext+flat(M))*parity(flat(W))*entry(K, M)*entry(G, W))


def kernel(A):
    return [[F(v) for v in row] for row in s.Matrix(A).inv().tolist()]


def fixture(n, seed, null):
    S = tuple(range(n))
    # K here includes the factor i. Every entry can join different sites.
    def skew(i, j, r):
        if i == j:
            return 0
        if i > j:
            return -skew(j, i, r)
        return 1+((i+1)*(j+4)+i*i+3*j+seed*(i+2)+r*(j+1)) % 13
    labels = (0, 1)
    def seam(i, j, spin):
        return -1 if spin and 2*abs(i-j) > n else 1
    A = [[[seam(i, j, spin)*skew(i, j, 1) if max(i, j) < n-null else 0
           for j in S] for i in S] for spin in labels]
    K = [[[seam(i, j, spin)*skew(i, j, 7) for j in S] for i in S]
         for spin in labels]
    B = [[[A[r][i][j]+K[r][i][j] for j in S] for i in S] for r in labels]
    if not all(s.Matrix(b).det() for b in B):
        return False
    G = [kernel(b) for b in B]
    for spin in labels:
        check(s.Matrix(A[spin]).rank() == n-null)
        check(s.Matrix(B[spin])*s.Matrix(G[spin]) == s.eye(n))
    # Two lift parities of each inverse entry. The seam labels distinguish
    # their sum and difference, without positing any shortest inverse.
    lifts = {(i, j): ((G[0][i][j]+G[1][i][j])/2, (G[0][i][j]-G[1][i][j])/2)
             for i, j in combinations(S, 2)}

    @lru_cache(None)
    def P(spin, U, internal=False):
        def retained(i, j):
            return ((i in U and j in U) if internal else (i in U or j in U))
        return pf([[-A[spin][i][j]-(K[spin][i][j] if retained(i, j) else 0)
                    for j in S] for i in S], S)
    shifted = [P(i, S) for i in labels]
    for spin in labels:
        for U in even_subsets(S):
            free = tuple(i for i in S if i not in U)
            restored = sum(pf(K[spin], M)*pf(G[spin], M)
                           for M in even_subsets(free))
            check(shifted[spin]*restored == P(spin, U))
            # Eq. (6) expanded from the original vacuum.
            direct = 0
            for V in even_subsets(S):
                other = tuple(i for i in S if i not in V)
                for pairs in pairings(V):
                    if all(i in U or j in U for i, j in pairs):
                        direct += (parity(flat(pairs)+other)*(-1)**(n//2)
                                   *entry(K[spin], pairs)*pf(A[spin], other))
            check(direct == P(spin, U))

    @lru_cache(None)
    def cycle_diff(C, M, W):
        diff = (signed_weight(K[1], G[1], M, W)-signed_weight(K[0], G[0], M, W))
        if len(C) <= 6:
            wind = sum(2*abs(i-j) > n for i, j in M)
            expanded = 0
            for terms in product(labels, repeat=len(W)):
                expanded += (((-1)**(wind+sum(terms))-1)
                             *prod(lifts[e][r] for r, e in zip(terms, W)))
            check(diff == parity(flat(M))*parity(flat(W))*entry(K[0], M)*expanded)
        return diff

    marked = wrong = 0
    for U in even_subsets(S):
        for M in pairings(U):
            for W in pairings(U):
                comps = components(U, M, W)
                check(signed_weight(K[0], G[0], M, W) == prod(
                    signed_weight(K[0], G[0], sub(M, C), sub(W, C)) for C in comps))
                mult = prod(cycle_diff(C, sub(M, C), sub(W, C)) for C in comps)
                marked += P(0, U)*mult
                wrong += P(0, U, True)*mult
    check(marked*shifted[1] == P(1, ())*shifted[0])
    failures = int(wrong*shifted[1] != P(1, ())*shifted[0])

    # Eq. (9). No shift edge on the external coordinates in the initial
    # restoration. All edges touching a removed vertex in the final insertion.
    for E in even_subsets(S):
        if not E:
            continue
        ext = E[1:]+E[:1] if seed % 2 else E[::-1]
        free = tuple(i for i in S if i not in E)
        direct = parity(ext+free)*(-1)**(len(free)//2)*pf(A[0], free)
        paths = wrong = 0
        for U in even_subsets(free):
            X = tuple(sorted(E+U))
            for M in pairings(U):
                for W in pairings(X):
                    CC = components(X, M, W)
                    if any(not set(E).intersection(C) for C in CC):
                        continue
                    check(all(len(set(E).intersection(C)) == 2 for C in CC))
                    val = signed_weight(K[0], G[0], M, W, ext)
                    paths += val*P(0, X)
                    wrong += val*P(0, X, True)
        check(paths == direct)
        failures += int(wrong != direct)
    check(failures > 0)
    return True


for n, null in ((6, 0), (6, 2), (6, 4), (6, 6), (8, 0), (8, 4)):
    check(any(fixture(n, seed, null) for seed in range(1, 20)))

# Fold accounting for paths that turn, reverse and wind.
for N in range(7, 37):
    for k in range(1, N+4):
        path = [((3*j+j//3) % N, (-1)**j if j % 5 else 0)
                for j in range(k)]
        costs = 0
        for offset in range(N):
            lens = [0, 0]
            for x, step in path:
                # Doubled coordinates, mirror at offset + one half.
                mid = (2*x+step-2*offset-1) % (2*N)
                if step and mid in (0, N):
                    lens[0] += 1
                    lens[1] += 1
                else:
                    lens[int(mid >= N)] += 2
                costs += int(min(mid, 2*N-mid, abs(mid-N)) <= 1)
            check(sum(lens) == 2*k)
        check(costs <= 4*k)

R, L = F(1, 8), F(441, 1760)
check(4*R+R < 1)
check(4*R-60 < -59)
check(4*R-60+1 < -58)
check(3*L < F(221, 220)-L)
check(R < L)
check(4*F(1, 32) == R)
print("Wilson nonlocal restoration exact checks passed:", count)
