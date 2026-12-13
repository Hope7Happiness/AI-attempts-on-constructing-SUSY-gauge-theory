"""Exact tests of the high-resolution row and rotation estimates."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod

count = 0


def check(x):
    global count
    assert x
    count += 1


def pf(A, I):
    if not I:
        return 1
    return sum((-1)**(k+1)*A[I[0]][I[k]]*pf(A, I[1:k]+I[k+1:])
               for k in range(1, len(I)))


def block(A, sites):
    return [[A[i][j] if sites[i] == sites[j] else 0
             for j in range(len(A))] for i in range(len(A))]


# Site partitions, their odd blocks, and contraction bounds for extended rows.
weights = [[Q(3, 5), Q(4, 5), 0], [Q(1, 3), Q(2, 3), Q(2, 3)], [0, 0, 1]]
for h in (2, 4, 6):
    A = [[(i-j)*(7+i*j)+int(i+1 == j)-int(j+1 == i)
          for j in range(h)] for i in range(h)]
    for sites in product(range(3), repeat=h):
        val = pf(block(A, sites), tuple(range(h)))
        if any(sites.count(x) % 2 for x in range(3)):
            check(val == 0)
        for x in set(sites):
            group = [i for i, t in enumerate(sites) if x == t]
            if len(group) > 1:
                check(sum(prod(weights[i % 3][y] for i in group) for y in range(3)) <= 1)


rot = [(p, s) for p in permutations(range(3)) for s in product((-1, 1), repeat=3)
       if prod(s) == (-1)**sum(i > j for k, i in enumerate(p) for j in p[k+1:])]
identity = (tuple(range(3)), (1, 1, 1))
check(len(rot) == 24)
# Finite signed permutation rotations have the required first and conjugation
# moments. Each parent in this diagnostic has a root and one other child.
for i, j, k, h in product(range(3), repeat=4):
    check(sum(s[i]*s[j] for p, s in rot if p[i] == k and p[j] == h)
          == 8*int(i == j and k == h))

for seed in range(1, 4):
    # Skew integer covariance on four child color triplets. A common denominator
    # 36 gives operator norm <=1 by both row and column sums.
    A = [[(i-j)*(i+j+1+seed) % 7 - 3 if i != j else 0 for j in range(12)]
         for i in range(12)]
    for i in range(12):
        for j in range(i):
            A[i][j] = -A[j][i]
    avg = [[0]*6 for _ in range(6)]
    second = [[0]*6 for _ in range(6)]
    for r, s in product(rot, repeat=2):
        g = [identity, r, identity, s]

        def entry(i, j):
            return sum(g[x][1][i%3]*g[y][1][j%3]*
                       A[3*x+g[x][0][i%3]][3*y+g[y][0][j%3]]
                       for x in [2*(i//3), 2*(i//3)+1]
                       for y in [2*(j//3), 2*(j//3)+1])

        # Actual compression entry equals entry(i,j)/72.
        B = [[entry(i, j) for j in range(6)] for i in range(6)]
        for i, j in product(range(6), repeat=2):
            avg[i][j] += B[i][j]
            second[i][j] += B[i][j]**2
        for i, j, k, h in combinations(range(6), 4):
            check(pf(B, (i, j, k, h)) ==
                  B[i][j]*B[k][h]-B[i][k]*B[j][h]+B[i][h]*B[j][k])
    for i, j in product(range(6), repeat=2):
        check(avg[i][j] == 24**2*A[6*(i//3)+i%3][6*(j//3)+j%3])
        check(2*second[i][j] <= 24**2*72**2)
        for k, h in product(range(6), repeat=2):
            check(2*abs(avg[i][j]*avg[k][h]) <=
                  24**2*(second[i][j]+second[k][h]))

for l in range(1, 25):
    alpha = Q(1, 3) if l == 1 else Q(2*l-1, 2*((2*l)**(2*l+1)-1))
    sigma = alpha/880
    exponent = sigma/(4*l+6)
    check((4*l+2)*exponent-sigma == -4*exponent)
    check(0 < exponent < Q(1, 880) and Q(1, 110)-exponent > Q(1, 220))
    check(sigma <= Q(1, 1760) and 1+alpha/2 <= Q(3, 2))
    for n in (32, 96, 288, 864):
        for b in (3, 9, 27, 81):
            for m in (Q(1, n*b), Q(2, n*b), Q(1, (n*b)**2)):
                check(Q(n**4, n**5)**l*(1+1/(b*m))**l ==
                      (Q(1, n)+1/(n*b*m))**l)

print("Overlap uniform cell rational checks passed:", count)
