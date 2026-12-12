"""Exact Wilson pole, local shift, transport and inverse identities."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
import sympy as sp

checks = Counter()
rng = Random(270536)


def ck(key, cond):
    if not cond:
        raise AssertionError(key)
    checks[key] += 1


for d in (1-F(1, 2592), 1+F(1, 2592), 1-F(1, 8080), 1+F(1, 8080)):
    for w in product([0, F(1, 8), F(3, 5), 1, F(7, 4), 2], repeat=3):
        h = d+sum(w)
        x = h*h+1+sum(z*(2-z) for z in w)-h*(d+1/d)
        y = (d+2-1/d)*sum(w)+2*sum(a*b for j, a in enumerate(w) for b in w[j+1:])
        ck('pole', x == y and ((not x) == (sum(w) == 0)) and x >= 0)
        ck('interior', x+h*(d+1/d-2)/2 > 0)
        ck('real gap', x+h*(d+1/d-2) >= (d-1)**2)

# A fixed finite face list, smoothed cone and its Bernstein transform.
def cone(x, u):
    return max((max(0, F(9-abs(j-x), 9))*min(1, 3*v)
                for j, v in enumerate(u)), default=0)


def bernstein(x, p, n):
    result = F(0)
    for k in product(range(n+1), repeat=len(p)):
        weight = F(1)
        for h, j in zip(p, k):
            weight *= comb(n, j)*h**j*(1-h)**(n-j)
        result += weight*cone(x, [F(2*j, n) for j in k])
    return result


for p in product([F(0), F(1, 6), F(1, 2), F(1)], repeat=2):
    for n in (2, 4, 6):
        q = [bernstein(x, p, n) for x in range(-3, 5)]
        for j, b in enumerate(q):
            ck('local floor', 0 <= b <= min(1, 6*sum(p)))
            ck('zero shift', (not b) == (sum(p) == 0))
            if j:
                ck('site variation', 9*abs(b-q[j-1]) <= 1)

# Real adjoint parallel transport along arbitrary short words and
# real seams. Keep a noncommuting background of signed permutations.
rot = (sp.eye(3), sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]]),
       sp.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]]))
for n in (5, 6, 9):
    field = {(x, j): rng.choice(rot) for x in product(range(n), repeat=2) for j in range(2)}

    def transport(x, word, seam):
        h, phase = sp.eye(3), 1
        position = list(x)
        for step in word:
            k = abs(step)-1
            old = position[k]
            position[k] += 1 if step > 0 else -1
            if old//n != position[k]//n:
                phase *= seam[k]
            y = [z % n for z in position]
            y[k] = min(old, position[k]) % n
            U = field[tuple(y), k]
            h = h*(U if step > 0 else U.T)
        return tuple(position), phase, h

    for _ in range(130):
        p = tuple(rng.randrange(n) for _ in range(2))
        seam = rng.choice(list(product((-1, 1), repeat=2)))
        word = rng.choices((1, -1, 2, -2), k=rng.randint(1, 18))
        y, s, h = transport(p, word, seam)
        ck('lift', s == (-1)**sum(a//n for a, b in zip(y, seam) if b == -1))
        zz, ss, hh = transport(y, [-z for z in reversed(word)], seam)
        ck('inverse', zz == p and ss*s == 1 and hh*h == sp.eye(3))
        j, k = rng.choice((-1, 1)), rng.choice((-2, 2))
        left = transport(p, word+[j, k], seam)
        right = transport(p, word+[k, j], seam)
        ck('swap signs', left[:2] == right[:2])
        face = transport(y, [j, k, -j, -k], seam)[2]
        ck('swap transport', left[2] == h*face*h.T*right[2])

# Shifted symmetric stencil in a charge-paired frame. Exact left
# residual powers and cancellation even at a zero of the original.
j2 = sp.Matrix([[0, 1], [-1, 0]])
for n in (3, 4, 5, 6):
    J = sp.kronecker_product(sp.eye(n), j2)
    lap = 2*sp.eye(n)
    for i in range(n):
        lap[i, (i+1) % n] = lap[(i+1) % n, i] = -1
    H = sp.kronecker_product(lap, sp.eye(2))
    ck('singular input', H.det() == 0)
    for t in (0, 1, 3, 10):
        q = sp.diag(*[t+(i+1 if i == n//2 else 0) for i in range(n)])
        B = J*(H+sp.I*sp.kronecker_product(q, sp.eye(2)))
        ck('skew and invertible', B.T == -B and B.det() != 0)
        Q = sp.Rational(1, 23)*J.inv()*(-sp.I)
        R = sp.eye(2*n)-Q*B
        X, A = sp.eye(2*n), sp.zeros(2*n)
        for j in range(1, 5):
            A = (A+X*Q).expand()
            X = (X*R).expand()
            ck('left residual', (A*B+X).expand() == sp.eye(2*n))
print(dict(checks))
print('Total', sum(checks.values()))
