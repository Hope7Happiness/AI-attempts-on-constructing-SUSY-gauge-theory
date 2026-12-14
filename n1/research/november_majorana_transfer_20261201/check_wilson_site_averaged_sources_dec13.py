"""Exact auxiliary tests of wilson_site_averaged_sources_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. Signed coordinate rotations
test the required first and second color moments. No claim on the
full Haar law is made on the basis of this finite subgroup.
"""

from fractions import Fraction as Q
from itertools import product, permutations

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def tr(A):
    return list(zip(*A))


def mul(A, B):
    bt = tr(B)
    return [[sum(x*y for x, y in zip(r, c)) for c in bt] for r in A]


def trace(A):
    return sum(row[i] for i, row in enumerate(A))


def matrix(f):
    return [[f(i, j) for j in range(3)] for i in range(3)]


def rot_list():
    big = []
    for p in permutations(range(3)):
        inv = sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        for a, b in product((-1, 1), repeat=2):
            signs = (a, b, a*b*(-1)**inv)
            big.append(matrix(lambda i, j: signs[i]*int(p[i] == j)))
    return big


def summed(seq):
    out = matrix(lambda i, j: 0)
    for A in seq:
        for i, j in product(range(3), repeat=2):
            out[i][j] += A[i][j]
    return out


I = matrix(lambda i, j: int(i == j))
grp = rot_list()
check(len(grp) == 24)
for A in grp:
    check(mul(A, tr(A)) == I)
    check(2*(3-trace(A)) == sum((A[i][j]-I[i][j])**2 for i, j in product(range(3), repeat=2)))
check(summed(grp) == matrix(lambda i, j: 0))
for i, j in product(range(3), repeat=2):
    E = matrix(lambda x, y: int((x, y) == (i, j)))
    same = summed(mul(mul(A, E), tr(A)) for A in grp)
    cross = summed(mul(mul(A, E), tr(B)) for A, B in product(grp, repeat=2))
    check(same == matrix(lambda x, y: 8*trace(E)*I[x][y]))
    check(cross == matrix(lambda x, y: 0))
    # The derivative of Pf([0,I+zE; -(I+zE)^T,0]) is -tr E.
    for A in grp:
        F = mul(mul(A, E), tr(A))
        def pf(ids):
            if not ids:
                return 1, 0
            p = t = 0
            u = ids[0]
            for k in range(1, len(ids)):
                v = ids[k]
                if u < 3 <= v:
                    a, b = pf(ids[1:k]+ids[k+1:])
                    p += (-1)**(k+1)*I[u][v-3]*a
                    t += (-1)**(k+1)*(F[u][v-3]*a+I[u][v-3]*b)
            return p, t
        check(pf(tuple(range(6))) == (-1, -trace(E)))

for n in (13, 16, 25, 26):
    for d in range(1, n//4):
        cells = [min(i//d, n//d-1) for i in range(n)]
        sizes = [cells.count(i) for i in sorted(set(cells))]
        check(all(d <= m < 2*d for m in sizes))
        for j in range(n):
            distance = min(j, n-j)
            splits = sum(cells[s] != cells[(s+j)%n] for s in range(n))
            check(splits*d <= n*distance)
        for x, y in product(range(n), repeat=2):
            if cells[x] != cells[y]:
                continue
            check(abs(x-y) == min(abs(x-y), n-abs(x-y)))
            for shift in (0, 1, n//2, n-1):
                root = cells[x]*d+shift
                def seam(i, j):
                    return -1 if (i//n-j//n)%2 else 1
                check(seam(root, x+shift)*seam(x+shift, y+shift)*seam(y+shift, root) == 1)

for d in range(1, 72):
    radial = range(1, 8*d+2)
    check(sum(r for r in radial)*d**4 <= 50*d**6)
    check(sum(Q(1, r) for r in radial) <= 1+(8*d+1).bit_length())
    check(sum(min(Q(1), Q(r, d))/r**3 for r in radial) <= Q(2, d))
    for r in (Q(d), d+Q(1, 2), d+Q(3, 4)):
        check(d**3/r**4 <= 1/r)
        check(1 <= 2*d/r)
        check(d**2*(1+(8*d+1).bit_length())/r**4 <= 6/r)

print(f"Wilson site averaged sources: {checks} exact checks passed")
