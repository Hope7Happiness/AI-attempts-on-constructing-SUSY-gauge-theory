"""Exact small-array tests for overlap_saturated_rows_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. Gaussian-integer paired
matrices, no continuum estimate or sampled gauge configurations.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial
from typing import NamedTuple


class Z(NamedTuple):
    x: int
    y: int = 0

    def __add__(self, v):
        return Z(self.x+v.x, self.y+v.y)

    def __neg__(self):
        return Z(-self.x, -self.y)

    def __mul__(self, v):
        return Z(self.x*v.x-self.y*v.y, self.x*v.y+self.y*v.x)

    def sq(self):
        return self.x*self.x + self.y*self.y


zero, one = Z(0), Z(1)
checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def minors(A, k):
    subsets = list(combinations(range(len(A)), k))

    def det(rows, cols):
        if not rows:
            return one
        v = zero
        for i, j in enumerate(cols):
            a = A[rows[0]][j]
            if a != zero:
                term = a*det(rows[1:], cols[:i]+cols[i+1:])
                v = v+(-term if i%2 else term)
        return v
    return {(r, c): det(r, c) for r, c in product(subsets, repeat=2)}


def direct(A):
    # Odd and even slots in separate order, so the pair form has
    # off-diagonal block A. Multiply all Grassmann factors directly.
    n = len(A)
    out = {0: one}
    for i, j in product(range(n), repeat=2):
        a = A[i][j]
        if a == zero:
            continue
        mask = (1 << i) | (1 << (n+j))
        for bits, value in list(out.items()):
            if bits & mask:
                continue
            sign = ((bits >> i).bit_count()+(bits >> (n+j)).bit_count()) % 2
            out[bits | mask] = out.get(bits | mask, zero)+value*(-a if sign else a)
    return out


# The leading power of t=1/epsilon in a polynomial of degree <=r.
def leading(values, r):
    return sum((x*Z((-1)**(r-i)*comb(r, i)) for i, x in enumerate(values)), zero)


for n, r, rank in ((4, 0, 0), (4, 2, 2), (4, 2, 1), (4, 4, 4), (5, 2, 2),
                   (4, 6, 4), (5, 4, 3)):
    for z in (zero, one, Z(2, -1), Z(-1, 2)):
        def entry(i, j, t):
            scalar = int(i == j)*(1+(t-1)*(1+i%2) if i < rank else 1)
            if (i-j)%2 == 0:
                return Z(scalar)
            return Z(0, 1+(i+j)%3)+z*Z(0, (i*j+2)%5-2)

        def A(t):
            return [[entry(i, j, t) for j in range(n)] for i in range(n)]
        seq = [direct(A(t)) for t in range(r+1)]
        top = (1 << rank)-1
        masks = set().union(*(set(f) for f in seq))
        values = {m: leading([f.get(m, zero) for f in seq], r) for m in masks}
        vol = 2**(rank//2)
        if rank < r:
            check(all(v == zero for v in values.values()))
            continue
        small = [row[r:] for row in A(1)[r:]]
        for m, v in values.items():
            if m & top != top or (m >> n) & top != top:
                check(v == zero)
        for a in range(n+1):
            total = sum(v.sq() for m, v in values.items() if m.bit_count() == 2*a)
            ref = 0 if a < r else sum(v.sq() for v in minors(small, a-r).values())
            check(total == (factorial(r)*vol)**2*ref)
            for s in (Q(1), Q(2, 3), Q(5, 9)):
                norm = total*s**(2*a)/(factorial(r)**2*s**(2*a)*comb(n, a))
                check(norm == Q(vol**2*ref, comb(n, a)))
            if a == r:
                check(total == (factorial(r)*vol)**2)
        if z in (zero, one):
            full = (1 << (2*n))-1
            free = next(iter(minors(small, n-r).values()))
            check(values.get(full, zero).sq() == (factorial(r)*vol)**2*free.sq())
            check(free.y == 0 and free.x > 0)

print(f"Overlap saturated rows: {checks} exact checks passed")
