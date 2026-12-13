"""Growing traces on overlap frames. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from collections import Counter
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


for eigs in product(range(3), repeat=4):
    for K in range(1, 5):
        optimum = sum(sorted(eigs, reverse=True)[:K])
        vals = [dot(eigs, d) for d in product(range(3), repeat=4) if sum(d) <= 2*K]
        check(max(vals) == 2*optimum)
        check(optimum <= min(sum(eigs), K*max(eigs)))

# Reduce the root multiplicities to their four independent factors.
for n, ell in product([2, 3, 4, 5], [3, 9, 27]):
    N = 3*n*ell
    finer = Counter((x+ell*y) % N for x in range(N) for y in range(3*n))
    for shift, offset in product(range(0, ell, 3), range(3)):
        roots = Counter((x+shift+ell*(3*y+offset)) % N
                        for x in range(N) for y in range(n))
        check(all(3*roots[x] == finer[x] == 3*n for x in range(N)))
    check(81*n**4 == (3*n)**4)
    p = (ell//3)**3
    check(2187*ell*p*n**4 == N**4)
    check(F(81, 81**2*12*n**4) == F(1, 12*(3*n)**4))

for i in range(1, 10):
    ell = 3**i
    for j in range(i+1):
        L0 = 3**j
        gaps = list(range(L0))
        for k in range(j, i):
            L = 3**k
            gaps.extend(range(L, 3*L))
            check(F(3*L-L, ell) == 2*F(L, ell))
            check(F(ell, L) * F(L, ell) == 1)
        check(gaps == list(range(ell)))

# Disjoint sites, arbitrary positive 2 by 2 contraction in each row.
def psd(a, b, c):
    return a >= 0 and b >= 0 and a*b >= c*c


for den in [2, 3, 4, 7]:
    for i, j, k in product(range(den+1), range(den+1), range(-den, den+1)):
        if not (psd(i, j, k) and psd(den-i, den-j, k)):
            continue
        left, right, cross = F(i, den), F(j, den), F(k, den)
        for L in [1, 3, 9]:
            tau = F(L, 27)
            squared = (2*12*cross)**2*2*tau
            check(squared <= 4*(12*2*tau*left)*(12*right))
            check(4*(12*2*tau*left)*(12*right) <= 96*tau*(12*right))

for d, h, x in product(range(1, 10), range(1, 10), range(21)):
    eta = F(1, d*d)
    root = F(x, 20)
    rhs = root**2+2*h*root/d+eta
    check(rhs <= (root+F(h, d))**2)
    for J in [1, 2, 4, 8]:
        check((root+F(h*J, d))**2 <= 2*root**2+2*h*h*J**2*eta)
for K, d in product([1, 12*32**4, 10**9, 10**50], [2, 10, 1000]):
    J = 0
    while 12*(32*3**J)**4 < K*d:
        J += 1
    check(K*d <= 12*(32*3**J)**4)
    check(J == 0 or 12*(32*3**(J-1))**4 < K*d)
print("Overlap growing trace:", checks, "exact checks")
