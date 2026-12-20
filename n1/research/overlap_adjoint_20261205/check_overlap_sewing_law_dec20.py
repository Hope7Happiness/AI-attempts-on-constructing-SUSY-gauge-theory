"""Issue #305. Finite conditional-law checks. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

hits = Counter()


def test(name, condition):
    if not condition:
        raise AssertionError(name)
    hits[name] += 1


def fiber():
    for j in range(1, 15):
        labels = range(4)
        nu = [Q(j, 3), Q(3, j), Q(1), Q(1, j+1)]
        levels = [1, 1, 2, 4]
        k = [[int(x == y) if x+y != 3 else Q(j, 2) for y in labels] for x in labels]
        raw = [[nu[x]*nu[y]*k[x][y] for y in labels] for x in labels]
        z = sum(map(sum, raw))
        for l in range(1, 7):
            s = [x for x in labels if levels[x] <= l]
            mass = sum(nu[x] for x in s)
            test('positive diagonal', sum(raw[x][y] for x, y in product(s, s)) >= mass**2/4)
            test('unrestricted denominator', z >= mass**2/4**l)
        h = [Q(1, 16**l) for l in levels]
        a = sum(b*c for b, c in zip(h, nu))
        test('weighted diagonal', a*a <= z)
        cancellation = sum(raw[x][y]*h[x]*h[y]/k[x][y] for x, y in product(labels, labels)
                           if k[x][y])
        test('null-set sign', 0 < cancellation < a*a)
        test('conditional expectation', cancellation/z <= 1)
        for x, y in product(labels, labels):
            p = nu[x]*nu[y]*h[x]*h[y]/a**2
            test('product reference', raw[x][y]/z <= k[x][y]*p/(h[x]*h[y]))


def singular():
    vals = (Q(1, 7), Q(2, 3), Q(1), Q(6, 5), Q(3))
    for slots in product(vals, repeat=4):
        # Singular values are exact squares for a one-Majorana power.
        k = prod(slots)
        both = prod(max(x*x, 1/x**2) for x in slots)
        pos = prod(max(1, x*x) for x in slots)
        test('absolute logarithm identity', both == pos**2/k**2)
        test('half factor', both >= max(k, 1/k)**2)
        # Compare both signs of the log for a relative determinant below one.
        test('negative side', both*k**2 == prod(
            x**4 for x in slots if x > 1))


def entropy():
    # Exponentiate times the total integer count.
    for j in range(1, 14):
        weights = [[j, 0, 3], [1, 2, j+1], [2, 1, 0]]
        marginal = [sum(a) for a in weights]
        column = list(map(sum, zip(*weights)))
        total = sum(marginal)
        pi = [Q(1, 7), Q(2, 7), Q(4, 7)]
        relative = mutual = Q(1)
        for x, y in product(range(3), repeat=2):
            a = weights[x][y]
            if a:
                relative *= (Q(a, total)/(pi[x]*pi[y]))**a
                mutual *= Q(a*total, marginal[x]*column[y])**a
        split = prod((Q(l, total)/p)**l for side in [marginal, column]
                     for l, p in zip(side, pi))
        test('marginal split', relative == mutual*split)
        test('mutual information', relative >= mutual >= 1)
    for k in range(1, 31):
        ratio = 2**k
        p = 32+12*k
        test('weighted rank', Q(ratio**9, 2**p) <= 1)
        for j in range(1, 23):
            # Sum the upper shell prices with linear multiplicities.
            test('Fourier shell', Q((2**j)**16, (2**j)**p) <= Q(1, 2**(16*j)))
    for n in range(2, 13):
        for t in range(1, n):
            # Conditional law (1,0), prior (1/n, 1-1/n), mixture weight t/n.
            a, b = n*t+n-t, (n-t)*(n-1)
            mixed = Q(a, n)**a * Q(b, n*(n-1))**b
            test('entropy dilution', mixed <= n**(n*t))
            test('mean domination', a >= t*n and b >= 0)


fiber()
singular()
entropy()
print(dict(hits))
print('PASS', sum(hits.values()))
