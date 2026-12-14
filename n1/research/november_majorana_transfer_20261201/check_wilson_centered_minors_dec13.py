"""Exact Gaussian-integer checks of wilson_centered_minors_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. No analytic uniformity is
inferred from these finite identities.
"""

from functools import lru_cache
from itertools import combinations, product
from typing import NamedTuple

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


class Z(NamedTuple):
    r: int
    t: int = 0

    def __neg__(self):
        return Z(-self.r, -self.t)

    def __add__(self, z):
        return Z(self.r+z.r, self.t+z.t)

    def __sub__(self, z):
        return self+(-z)

    def __mul__(self, z):
        return Z(self.r*z.r-self.t*z.t, self.r*z.t+self.t*z.r)

    def conj(self):
        return Z(self.r, -self.t)

    def sq(self):
        return self.r**2 + self.t**2


zero, one = Z(0), Z(1)


def mat(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


def pair(i, j):
    return Z(int(j == i+1 and i%2 == 0)-int(i == j+1 and j%2 == 0))


def tr(A):
    return list(zip(*A))


def times(A, *rest):
    for B in rest:
        bt = tr(B)
        A = [[sum((x*y for x, y in zip(r, c)), zero) for c in bt] for r in A]
    return A


def trace(A):
    return sum((row[i] for i, row in enumerate(A)), zero)


def hs2(A):
    return sum(x.sq() for row in A for x in row)


def pf(A):
    @lru_cache(None)
    def p(ids):
        if not ids:
            return one
        t = zero
        for k in range(1, len(ids)):
            a = A[ids[0]][ids[k]]
            if a != zero:
                v = a*p(ids[1:k]+ids[k+1:])
                t = t+v if k%2 else t-v
        return t
    return p


def direct(A):
    # Multiply all elementary exterior factors in reverse lexicographic
    # order. Distinct generators anticommute and a duplicate kills the word.
    out = {0: one}
    for i, j in reversed(list(combinations(range(len(A)), 2))):
        x = A[i][j]
        if x == zero:
            continue
        mask = (1 << i) | (1 << j)
        for m, v in list(out.items()):
            if m & mask:
                continue
            sign = ((m >> i).bit_count()+(m >> j).bit_count()) % 2
            out[m | mask] = out.get(m | mask, zero) + v*(-x if sign else x)
    return out


def doubled(y, k):
    n = len(y)
    def entry(i, j):
        if i < n and j < n:
            return y[i][j]
        if i >= n and j >= n:
            return -y[i-n][j-n].conj()
        return Z(int(j == i+n and i >= k)-int(i == j+n and j >= k))
    return mat(2*n, entry)


def test(H, k):
    n = len(H)
    b = mat(n, lambda i, j: pair(i, j) if max(i, j) < k else zero)
    y = mat(n, lambda i, j: b[i][j]-H[i][j])
    p = pf(y)
    total = 0
    for bits in product((0, 1), repeat=n-k):
        ids = tuple(range(k))+tuple(i+k for i, flag in enumerate(bits) if flag)
        t = p(ids)
        check(len(ids)%2 == 0 or t == zero)
        total += t.sq()
    A, D = doubled(y, k), doubled(b, k)
    check(pf(A)(tuple(range(2*n))) == Z((-1)**(n*(n-1)//2)*total))
    check(times(tr(D), D) == mat(2*n, lambda i, j: Z(int(i == j))))
    X = times(tr(D), mat(2*n, lambda i, j: A[i][j]-D[i][j]))
    check(trace(X) == Z(2*trace(times(b, H)).r))
    check(hs2(X) == 2*hs2(H))
    # First Pfaffian variation, by replacing a single pair.
    slope = sum((-H[i][i+1] for i in range(0, k, 2)), zero)
    check(slope+slope == trace(times(b, H)))
    return p


def z(i, j, seed):
    return Z((5*i+3*j+i*j+seed)%5-2, (3*i+7*j+2*seed+2*i*j)%5-2)


for k, m, seed in product((0, 2, 4), range(6), range(5)):
    n = k+m
    H = mat(n, lambda i, j: z(i, j, seed)-z(j, i, seed))
    test(H, k)

survived = 0
for n, m, seed in product((2, 4), range(6), range(8)):
    J = mat(n, pair)
    # For seed zero the mass source cancels the entire skew action.
    V = mat(n, lambda i, j: Z((-1)**i*int(i == j)) if seed == 0 else z(i, j, seed))
    T = [[Z(int(i == j)) if seed == 0 else z(j+2, i, seed+1)
          for j in range(m)] for i in range(n)]
    Q = [r+s for r, s in zip(V, T)]
    skew = times(V, J, tr(V))
    H = times(tr(Q), tr(J), Q)
    p = test(H, n)
    check(trace(times(J, mat(n, lambda i, j: H[i][j]))) ==
          trace(times(tr(J), skew)))

    def original(i, j):
        if j < n:
            return -J[i][j]-skew[i][j] if i < n else T[j][i-n]
        return -T[i][j-n] if i < n else zero

    grass = direct(mat(n+m, original))
    for mask in range(1 << m):
        ids = tuple(range(n))+tuple(n+i for i in range(m) if mask & (1 << i))
        coeff = grass.get((1 << n)-1+(mask << n), zero)
        check(coeff == Z((-1)**(n//2))*p(ids))
        if seed == 0:
            check(coeff.sq() == int(mask == (1 << n)-1))
            survived += int(coeff != zero)
check(survived == 6)

print(f"Wilson centered minors: {checks} exact checks passed")
