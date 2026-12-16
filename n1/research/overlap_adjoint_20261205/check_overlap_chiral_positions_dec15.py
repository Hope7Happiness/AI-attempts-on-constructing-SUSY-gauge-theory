"""Exact small paired-space checks of the chiral positions, issue 305."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, factorial, prod

import sympy as s

hits = Counter()


def check(key, value):
    if not value:
        raise AssertionError((key, hits))
    hits[key] += 1


def powerset(seq):
    for j in range(len(seq)+1):
        yield from combinations(seq, j)


def slots(indices):
    return [2*i+j for i in indices for j in (0, 1)]


def clean(m):
    return m.applyfunc(s.expand)


def pf(a):
    @lru_cache(None)
    def rec(p):
        if not p:
            return s.Integer(1)
        return s.expand(sum((-1)**(j+1)*a[p[0], p[j]]*rec(p[1:j]+p[j+1:])
                            for j in range(1, len(p)) if a[p[0], p[j]]))
    return rec(tuple(range(a.rows)))


J = s.Matrix([[0, 1], [-1, 0]])
I = s.I
units = [s.eye(2), J, s.diag(I, -I), s.Matrix([[0, I], [I, 0]])]


def paired(n, d, seed):
    q = s.eye(2*n)
    for j in range(n+2):
        i, k = j % n, (j+1+(seed % 2)) % n
        w = units[(j+seed) % len(units)]
        rot = s.eye(2*n)
        for h in [i, k]:
            rot[2*h:2*h+2, 2*h:2*h+2] = s.eye(2)*s.Rational(3, 5)
        rot[2*i:2*i+2, 2*k:2*k+2] = w*4/5
        rot[2*k:2*k+2, 2*i:2*i+2] = -w.H*4/5
        q = clean(rot*q)
    E = q[:, :2*d]
    check('isometry', clean(E.H*E) == s.eye(2*d))
    check('paired', clean(s.diag(*([J]*n))*E.conjugate()) ==
          E*s.diag(*([J]*d)))
    return E


def diagnostic(n, d, seed):
    E = paired(n, d, seed)
    # Test a finite chiral compression with regular complement equal to one.
    # There is no claim that this projection is a Wilson sign of gauge links.
    labels = tuple(range(n))
    D = s.eye(2*n)-clean(E*E.H)
    check('kernel', clean(D*E) == s.zeros(2*n, 2*d))
    charge = s.diag(*([J]*n))
    A = clean(charge*D)
    check('skew', A.T == -A)
    H = [clean(E[2*i:2*i+2, :].H*E[2*i:2*i+2, :]) for i in labels]
    raw = {}
    for subset in powerset(labels):
        remaining = slots([x for x in labels if x not in subset])
        raw[subset] = pf(A.extract(remaining, remaining))
    law = {}
    for subset in powerset(labels):
        # Expanding the original row pairs and the -1 contact independently.
        coefficient = sum((-1)**(len(subset)-len(b))*raw[b] for b in powerset(subset))
        if len(subset) != d:
            check('other degrees', coefficient == 0)
            continue
        minor = s.expand(E[slots(subset), :].det(method='domain-ge'))
        check('paired minor', minor.is_real and minor >= 0)
        check('centered Berezin', coefficient == minor)
        law[subset] = coefficient
    check('normalization', sum(law.values()) == 1)
    line_mass = [a.trace()/(2*d) for a in H]
    for a in powerset(labels):
        h = sum((H[i] for i in a), s.zeros(2*d))
        cnt = {b: len(set(a) & set(b)) for b in law}
        mu = h.trace()/(2*d)
        mean = sum(p*cnt[b] for b, p in law.items())
        check('mean', mean == d*mu)
        for l in range(1, d+1):
            moment = sum(p*comb(cnt[b], l) for b, p in law.items())
            check('factorial upper', 0 <= moment <= comb(d, l)*mu**l)
        for z in [0, 2]:
            pgf = sum(p*z**cnt[b] for b, p in law.items())
            check('count determinant',
                  pgf**2 == (s.eye(2*d)+(z-1)*h).det(method='domain-ge'))
        check('two labels', sum(p*cnt[b]*(cnt[b]-1) for b, p in law.items())
              == (h.trace()/2)**2-s.expand((h*h).trace())/2)
    for i, j in permutations(labels, 2):
        both = sum(p for b, p in law.items() if i in b and j in b)
        check('mixed', both == d*d*line_mass[i]*line_mass[j] -
              s.expand((H[i]*H[j]).trace())/2)
        check('repulsion', both <= d*d*line_mass[i]*line_mass[j])
    for g in [1, 2, 3]:
        site = [j//g for j in labels]
        for r in [0, 1, 2]:
            near = lambda i, j: abs(site[i]-site[j]) <= r
            collision = sum(p for b, p in law.items()
                            if any(near(i, j) for i, j in combinations(b, 2)))
            bound = sum(line_mass[i]*line_mass[j] for i in labels for j in labels
                        if near(i, j))*d**2/2
            check('collision upper', collision <= bound)
            for i in labels:
                m = sum(line_mass[j] for j in labels if 0 <= site[j]-site[i] <= r)
                check('collision lower', (d*m-1)/(d-1) <= collision)
        profiles = [[(2*i-j+seed) % 5 for j in site] for i in range(d)]
        ordered = sum(p*sum(prod(profiles[i][j] for i, j in enumerate(seq))
                            for seq in permutations(b)) for b, p in law.items())
        mixed = 0
        for a in powerset(tuple(range(d))):
            h = sum((sum(profiles[i][j] for i in a)*H[j] for j in labels),
                    s.zeros(2*d))
            mixed += (-1)**(d-len(a))*pf(clean(h*s.diag(*([J]*d))))
        check('polarization', ordered == mixed)
        check('ordered lower', mixed >= factorial(d)*prod(min(f) for f in profiles))
        check('ordered upper', mixed <= factorial(d)*prod(max(f) for f in profiles))


for n, d in [(4, 2), (6, 4)]:
    for seed in range(3):
        diagnostic(n, d, seed)
print(dict(hits))
print(sum(hits.values()), "exact checks passed")
