"""Exact tests of the inclusive quartet bounds, including zero and unit modes."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

from sympy import Matrix, Rational, diag, eye, kronecker_product

checks = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError((label, checks[label]))
    checks[label] += 1


# A rational normal compression with two distinct charge pairs per quartet.
# In a group of four real coordinates take opposite rotations on the pairs.
rot = Matrix([[3, 4], [-4, 3]])/5
one = eye(2)
for seed in range(1, 9):
    v = Matrix([seed, -2, 1, 4, 0, seed-3])
    q = (eye(6)-2*v*v.T/v.dot(v))[:4, :]
    Q = kronecker_product(q, one)
    test('isometry', Q*Q.T == eye(8))
    pi = {S: q[:, list(S)].det()**2 for S in combinations(range(6), 4)}
    test('pair law', sum(pi.values()) == 1)
    for i in range(6):
        test('marginal', sum(w for S, w in pi.items() if i in S)
             == (Q.T*Q)[2*i:2*i+2, 2*i:2*i+2].trace()/2)
    for d in ((5, 3, 1), (3, 3, 2), (2, 1, 0)):
        weights = [Rational(x) for x in d for _ in range(2)]
        H = diag(*(x*one for x in weights))
        A = diag(*(x*(rot if i % 2 else rot.T) for i, x in enumerate(weights)))
        test('normal', A.T*A == H*H == A*A.T)
        test('polar wedge', abs((Q*A*Q.T).det()) <= (Q*H*Q.T).det())
        avg = sum(w*prod(weights[i] for i in S) for S, w in pi.items())
        test('mixture', avg**2 == (Q*H*Q.T).det())

n, l, K = 5, 2, 3
m, x = F(1, 5), F(2, 7)
sets = [list(combinations(range(n), j)) for j in range(n+1)]
for values in combinations_with_replacement((0, F(1, 26), F(1, 3), 1), n):
    def term(S, mass):
        return prod(mass**2*(1-v) if i in S else v
                    for i, v in enumerate(values))

    masses = {S: term(S, m) for row in sets for S in row}
    pm = prod(v+m*m*(1-v) for v in values)
    test('full mass', sum(masses.values()) == pm)
    for j in range(1, l+1):
        first, tail = tuple(range(j)), tuple(range(K, K+j))
        for a in range(j, n+1):
            p = sum(masses[S] for S in sets[a])
            inc = {I: sum(masses[S] for S in sets[a] if set(I) <= set(S))
                   for I in sets[j]}
            test('lower exchange', inc[first] == max(inc.values()))
            test('upper exchange', all(inc[tail] <= w for I, w in inc.items()
                                       if max(I) < K+j))
            test('first density', comb(n, j)*inc[first] >= comb(a, j)*p)
            test('tail density', comb(K+j, j)*inc[tail] <= comb(a, j)*p)
        for I in sets[j]:
            for r in (0, F(1, 4), F(1, 2)):
                s = m*r
                extra = sum(w*r**(2*(len(S)-j)) for S, w in masses.items()
                            if set(I) <= set(S))
                # Cross-multiplied polynomial identity (3), no division by p_s.
                base = prod(1-v if i in I else v+s*s*(1-v)
                            for i, v in enumerate(values))
                test('additional marks', (x*(x+2*s))**j*base
                     == (x*(x+2*s)/m**2)**j*extra)
                if not r:
                    test('massless limit', extra == masses[I])
                else:
                    ps = prod(v+s*s*(1-v) for v in values)
                    q = [s*s*(1-v)/(v+s*s*(1-v)) for v in values]
                    test('circle quotient', prod(1+x*(x+2*s)/s**2*z for z in q)
                         * ps == prod(v+(s+x)**2*(1-v) for v in values))
                    test('insertion', ps*prod(q[i] for i in I) == s**(2*j)*base)
    q = [m*m*(1-v)/(v+m*m*(1-v)) for v in values]
    for S in combinations(range(2*n), 2*l):
        I = [i//2 for i in S[::2]]
        test('distinct', len(set(I)) == l)
        test('adjacent majorant', prod(1+3*q[i//2] for i in S)
             <= prod((1+3*q[i])**2 for i in I))
        hits = sum(i < 2*K for i in S)
        for j in range(1, l+1):
            total = sum(prod(q[i] for i in T) for T in combinations(I, j))
            test('ordered hit', total <= (hits*comb(l-1, j-1)*prod(q[:j])
                                          + comb(l, j)*prod(q[K:K+j])))
for j, extra in product(range(1, 33), range(81)):
    test('count weight', comb(j+extra, j)*F(1, 4)**extra <= F(4, 3)**(j+1))
print(dict(checks))
print('Overlap inclusive marks:', sum(checks.values()), 'exact checks passed')
