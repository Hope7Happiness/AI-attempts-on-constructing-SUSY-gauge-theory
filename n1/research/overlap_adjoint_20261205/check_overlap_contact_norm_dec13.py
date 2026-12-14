"""Exact terminal contact determinants and independent ordinary Pfaffians."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import prod

checks = Counter()


def ck(label, ok):
    if not ok:
        raise ArithmeticError(label)
    checks[label] += 1


r = range(4)
s = range(8)
signs = {p: (-1)**sum(p[i] > p[j] for i, j in combinations(r, 2))
         for p in permutations(r)}


def det(A):
    return sum(t*prod(A[i][p[i]] for i in r) for p, t in signs.items())


def inverse(A):
    d = det(A)
    if not d:
        raise ArithmeticError('singular')
    return [[sum(t*prod(A[k][p[k]] for k in r if k != j)
                 for p, t in signs.items() if p[j] == i)/F(d)
             for j in r] for i in r]


def tr(A):
    return list(zip(*A, strict=True))


def mm(A, *rest):
    for B in rest:
        A = [[sum(x*y for x, y in zip(a, b, strict=True)) for b in tr(B)] for a in A]
    return A


def add(A, B, f=1):
    return [[A[i][j]+f*B[i][j] for j in r] for i in r]


def diag(a):
    return [[a[i]*int(i == j) for j in r] for i in r]


I = diag([1]*4)


def read(A):
    @cache
    def pf(J):
        if not J:
            return F(1)
        return sum((-1)**(i+1)*A[J[0]][J[i]]*pf(J[1:i]+J[i+1:])
                   for i in range(1, len(J)) if A[J[0]][J[i]])
    terms = {T: pf(tuple(s)+tuple(8+j for j in T))
             for k in range(0, 9, 2) for T in combinations(s, k)}
    pf.cache_clear()
    return terms


def moments(D, w, root):
    # root^2=b. Each line carries the full two-dimensional charge pair.
    b = root**2
    c = F(b-1, 2*b)
    a = F(b+1, 2*b)
    A = [[F(0)]*16 for _ in range(16)]
    for i in s:
        A[i+8][i] = w[i//2]/root
        A[i][i+8] = -A[i+8][i]
        for j in s:
            spin = (-1)**(i//4+i % 2)*int(i % 2 != j % 2)
            A[i][j] = spin*D[i//2][j//2]
            A[i+8][j+8] = -c*int(i//2 == j//2)*spin*w[i//2]**2
    ck('skew', all(A[i][j] == -A[j][i] for i, j in product(range(16), repeat=2)))
    B = read(A)
    H = [a*x*x for x in w]
    M = [x*x/b for x in w]
    L2 = [1/(1+x*x) for x in H]
    G = {T: prod((-1)**(1+i//2)*H[i] for i in r if 2*i in T)
         if all((2*i in T) == (2*i+1 in T) for i in r) else 0 for T in B}
    g = sum(x*x for x in G.values())
    ck('contact', g == prod(1+x*x for x in H))

    def P(m):
        return det(add(D, mm(add(I, D, -1), diag(m))))

    p = det(D)
    ck('empty', B[()] == p >= 0)
    total = sum(x*x for x in B.values())
    err = sum((B[t]-p*G[t])**2 for t in B)
    cross = sum(G[t]*B[t] for t in B)
    ck('mixed', cross == g*P([x*y*z for x, y, z in zip(H, M, L2, strict=True)]))
    ck('contact subtraction', err == total-2*p*cross+p*p*g)
    low = P([x*y for x, y in zip(M, L2, strict=True)])
    # Scalar P(t M) has degree at most four and only even powers.
    t2 = max((z for x, z in zip(w, L2, strict=True) if x), default=1)
    u = P(M)-p
    v = P([2*x for x in M])-p
    high = p+u*t2+(v-4*u)/F(12)*(t2*t2-t2)
    ck('even', P([-x for x in M]) == P(M))
    ck('order', p <= low <= high <= P(M))
    ck('norm', g*low*low <= total <= g*high*high)
    ck('error', 0 <= err <= g*(high*high-p*p))
    if max(H) <= 1:
        ck('lower', err >= g*(1-max(H)**2)*(low*low-p*p))
    if len(set(w)-{0}) <= 1:
        ck('equal', total == g*high*high)
    if not p and min(w):
        ck('singular', total == err > 0)
    if not p:
        return

    # The spin-duplicate determinant removes the square root.
    T = diag([x/root for x in w])
    K = mm(T, add(inverse(D), I, -1), T)
    ck('skew kernel', not any(map(any, add(K, tr(K)))))
    h = diag(H)
    full = det(add(I, mm(tr(add(h, K)), add(h, K))))
    ck('Gaussian', total == p*p*full)
    # X=L K L is similar to L^2 K by a positive diagonal commuting
    # with h. Use the same similarity on X and -X before taking det.
    X = mm(diag(L2), K)
    Z = mm(X, inverse(add(I, X)))
    Zstar = mm(X, inverse(add(I, X, -1)))
    gain = det(add(I, mm(h, Z, h, Zstar), -1))
    ck('Schur', gain >= 1 and total == g*low*low*gain)
    if mm(K, h) != mm(h, K):
        ck('strict', full < det(add(add(I, mm(h, h)), mm(tr(K), K))))


U = [[F(3, 5), F(4, 5)], [F(-4, 5), F(3, 5)]]
V = [[F(5, 13), F(12, 13)], [F(-12, 13), F(5, 13)]]
Q = [[(U if i < 2 else V)[i % 2][j % 2] if i//2 == j//2 else 0 for j in r]
     for i in r]
for spectrum in ((1, 2), (0, -3), (None, 1), (None, None)):
    D = [[F(0)]*4 for _ in r]
    for i, t in enumerate(spectrum):
        if t is None:
            continue
        x = F(1, 1+t*t)
        D[i][i] = D[i+2][i+2] = x
        D[i][i+2], D[i+2][i] = -t*x, t*x
    D = mm(Q, D, tr(Q))
    ck('circle', add(D, tr(D)) == mm(diag([2]*4), tr(D), D))
    for root in (1, 3):
        for row in ((0,)*4, (1,)*4, (4,)*4, (3, 0, 0, 3),
                    (0, 4, 3, 2), (1, 2, 3, 4), (8, 6, 3, 1), (9, 7, 11, 4)):
            moments(D, [F(i, 4) for i in row], root)

for n in range(1, 6):
    for R in product(range(1, 5), repeat=n):
        ck('site radii', sum(x*x for x in R) <= n+prod(x*x for x in R)-1)
        ck('product', prod(x*x for x in R)**3 == prod(x**6 for x in R))
for n in range(2, 7):
    for R in product((F(0), F(1, 2), F(2, 3), F(1)), repeat=n):
        ck('small', 2*prod(R) <= sum(x*x for x in R))

print('Overlap contact norm:', sum(checks.values()), 'exact checks passed')
