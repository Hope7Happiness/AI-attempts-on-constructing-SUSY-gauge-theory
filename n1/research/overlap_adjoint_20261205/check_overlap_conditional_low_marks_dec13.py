"""Finite diagnostics for overlap_conditional_low_marks_dec13.md.

OpenAI Codex GPT-6 /root under Li Botao, issue 305.
Use rational spectral data, including exact zeros.  No gauge model is sampled.
"""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def clipped(s, d, h):
    # Integrate the counting function, using its right-continuous value.
    cuts = sorted({d, h, *(v for v in s if d < v < h)})
    return ((1/h**2-1)*sum(v <= h for v in s)
            + sum((a**-2-b**-2)*sum(v <= a for v in s)
                  for a, b in zip(cuts, cuts[1:])))


def all_sets(n):
    for k in range(n+1):
        yield from combinations(range(n), k)


def run(s, d, h, m):
    n = len(s)
    cap = 1/d**2-1
    odds = [max(d, v)**-2-1 if v <= h else 0 for v in s]
    high = [v**-2-1 for v in s if v > h]
    H = sum(high)
    total = clipped(s, d, h)
    check(total == sum(odds))
    check(total-clipped(s, d, d) == sum(v**-2-1 for v in s if d < v <= h))
    full = [Q(0)]*(n+1)
    low = [Q(0)]*(n+1)
    pmass = [Q(0)]*(n+1)
    pnohigh = [Q(0)]*(n+1)
    kernel = {i for i, v in enumerate(s) if v == 0}
    for S in all_sets(n):
        j = len(S)
        value = prod((1-v*v if i in S else v*v) for i, v in enumerate(s))
        if not kernel.issubset(S):
            check(value == 0)
        else:
            left = sum(v**-2-1 for i, v in enumerate(s) if v <= h and i not in S)
            check(left >= total-j*cap)
        full[j] += value
        l = sum(s[i] <= h for i in S)
        pmass[l] += value*m**(2*j)
        if l == j:
            low[j] += value
            pnohigh[j] += value*m**(2*j)
    check(sum(pmass) == prod(v*v+m*m*(1-v*v) for v in s))
    f_inv = prod(1+m*m*w for w in high)
    e = [sum(prod(t) for t in combinations(high, j)) for j in range(n+1)]
    for j in range(n+1):
        check(pnohigh[j] == m**(2*j)*low[j])
        check(pmass[j] == pnohigh[j]*f_inv)
        check(full[j] == sum(e[a]*low[j-a] for a in range(j+1)))
        check(factorial(j)*e[j] <= H**j)
        if not j:
            continue
        # Worst remaining sum after j-1 removals, with clipping.
        L = sum(sorted(odds)[:n-j+1])
        check(j*low[j] >= L*low[j-1])
        check(low[j]*(L+H)**j >= full[j]*L**j)
        check(factorial(j)*pmass[j] >= pmass[0]*(L*m*m)**j)
        if L > 0 and full[j]:
            check(low[j] > 0)
    return pmass, pnohigh, f_inv


for length in range(1, 7):
    records = []
    for s in combinations_with_replacement([Q(i, 4) for i in range(5)], length):
        records.append(run(s, Q(1, 4), Q(1, 2), Q(1, 7)))
        run(s, Q(1, 2), Q(3, 4), Q(1, 5))
    # Check conditioning across several fields with unequal weights.
    for j in range(length+1):
        left = [(i+1)*p[j] for i, (p, _, _) in enumerate(records)]
        right = [(i+1)*p[j]*g for i, (_, p, g) in enumerate(records)]
        check(sum(left) > 0)
        check([v/sum(left) for v in left] == [v/sum(right) for v in right])

# Changing the moment order, before rounding, costs exactly ell/b.
for power in range(9):
    N = 32*3**power
    V = N**4
    for j in range(power+1):
        b = 3**j
        n = N//b
        for k in {1, n**4//2, n**4}:
            for a in (1, k, 3*k):
                check((a*b)**4 <= 3*V*a**3)
        for ell in (1, b, max(1, b//3)):
            for eta in (Q(1, 4), Q(1, 7)):
                r = -((-V*eta)//b)
                check(2*r <= V)
                check(Q(r*ell, V) <= eta*Q(ell, b)+Q(ell, V))

# A 1-D seam test of the full grid vs a deterministic subset of cells.
# Each cell projector retains its off-diagonal matrix elements.
for b in (1, 3, 9):
    for n in (2, 3, 4):
        N = n*b
        matrices = []
        for cell in range(n):
            a = [[0]*N for _ in range(N)]
            for origin in range(N):
                start = origin+b*cell
                for i in range(start, start+b):
                    for j in range(start, start+b):
                        a[i % N][j % N] += (-1)**(i//N+j//N)
            matrices.append([v for row in a for v in row])
        for S in all_sets(n):
            check(all(n*sum(row[i] for k, row in enumerate(matrices) if k in S)
                      == len(S)*sum(row[i] for row in matrices) for i in range(N*N)))

print(f"Overlap conditional low marks: {checks} exact checks passed")
