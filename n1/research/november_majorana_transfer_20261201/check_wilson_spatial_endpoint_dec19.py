"""Exact finite restoration and signs for wilson_spatial_endpoint_dec19.md."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import prod

checks = 0


def test(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def subsets(word):
    for length in range(len(word)+1):
        yield from combinations(word, length)


def remove(word, part):
    return tuple(i for i in word if i not in part)


def pf(a):
    if not a:
        return Q(1)
    result = 0
    for j in range(1, len(a)):
        keep = tuple(i for i in range(1, len(a)) if i != j)
        result += (-1)**(j-1)*a[0][j]*pf(
            tuple(tuple(a[i][k] for k in keep) for i in keep))
    return result


def inverse(a):
    k = len(a)
    aug = [list(row)+[Q(i == j) for j in range(k)] for i, row in enumerate(a)]
    for i in range(k):
        pivot = next(j for j in range(i, k) if aug[j][i])
        aug[i], aug[pivot] = aug[pivot], aug[i]
        aug[i] = [x/aug[i][i] for x in aug[i]]
        for j in range(k):
            if j == i:
                continue
            aug[j] = [v-aug[j][i]*w for v, w in zip(aug[j], aug[i])]
    return tuple(tuple(row[k:]) for row in aug)


def skew_sum(a, pairs, weights):
    return tuple(tuple(a[i][j]+sum(
        t*(x[i]*y[j]-y[i]*x[j]) for (x, y), t in zip(pairs, weights))
                       for j in range(len(a))) for i in range(len(a)))


def make(seed, n):
    a = [[Q((2*i+seed*j+i*j+seed**2) % 11-5) for j in range(n)]
         for i in range(n)]
    return tuple(tuple(a[i][j]-a[j][i] for j in range(n))
                 for i in range(n))


def parity(n):
    return tuple(tuple(Q((i//2 == j//2)*(j-i)) for j in range(n))
                 for i in range(n))


def verify_restoration():
    n = 6
    unit = tuple(tuple(Q(i == j) for j in range(n)) for i in range(n))
    rows = unit+tuple(tuple(Q((i+j*j+3*j) % 5-2) for j in range(n))
                      for i in range(4))
    # Nonorthogonal, shared and repeated row labels, including an exactly
    # vanishing pair. The shift parameter is real for polynomial tests.
    pairs = ((0, 1), (6, 2), (7, 8), (0, 1), (3, 3))
    vectors = tuple((rows[i], rows[j]) for i, j in pairs)
    labels = tuple(range(len(pairs)))
    weights = tuple(Q(i+1, 3+i) for i in labels)
    matrices = (parity(n),) + tuple(make(i, n) for i in range(1, 9))
    singular_examples = 0
    family = []
    for base in matrices:
        shifted = skew_sum(base, vectors, weights)
        if pf(shifted) == 0:
            continue
        singular_examples += int(pf(base) == 0)
        g = inverse(shifted)
        contractions = tuple(tuple(
            sum(x[i]*g[i][j]*y[j] for i, j in product(range(n), repeat=2))
            for y in rows) for x in rows)
        def wick(word):
            return pf(tuple(tuple(contractions[i][j] for j in word) for i in word))
        values = {}
        for word in subsets(labels):
            slots = sum((pairs[i] for i in word), ())
            values[word] = wick(slots)
        def restore(kept, external):
            available = remove(labels, kept)
            return (-1)**(n//2)*pf(shifted)*sum(
                prod(weights[i] for i in part)*
                wick(external+sum((pairs[i] for i in part), ()))
                for part in subsets(available))
        for kept in subsets(labels):
            aux = skew_sum(base, vectors, [weights[i] if i in kept else 0
                                          for i in labels])
            test(restore(kept, ()) == (-1)**(n//2)*pf(aux))
            if kept in ((), (0,), (1, 2), labels):
                for ext in ((0, 0), (2, 5), (8, 6), (6, 8), (1, 7)):
                    # Coefficient in Pf(-aux+t x wedge y).
                    changed = skew_sum(aux, [(rows[ext[0]], rows[ext[1]])], [-1])
                    test(restore(kept, ext) ==
                         (-1)**(n//2)*(pf(changed)-pf(aux)))
        family.append(values)
    test(singular_examples > 0)

    def connected(values):
        result = {}
        for word in subsets(labels):
            if word:
                result[word] = values[word]-sum(
                    result[part]*values[remove(word, part)]
                    for part in subsets(word)
                    if word[0] in part and part != word)
        return result

    for first, second in product(family, repeat=2):
        left, right = connected(first), connected(second)
        @lru_cache(None)
        def marked(word):
            if not word:
                return Q(1)
            return sum((left[part]-right[part])*marked(remove(word, part))
                       for part in subsets(word) if word[0] in part)
        for word in subsets(labels):
            test(first[word] == sum(marked(part)*second[remove(word, part)]
                                    for part in subsets(word)))


def lift():
    for period in (15, 16, 31, 32):
        for anchor, i, j in product(range(period), range(-3, 4), range(-3, 4)):
            left = (anchor+i)//period
            right = (anchor+j)//period
            test((left+right) % 2 == ((anchor+i) % period+j-i)//period % 2)
        for steps in product((-3, 0, 2, 4), repeat=5):
            value, signs = 0, 0
            for step in steps:
                signs += (value+step)//period
                value = (value+step) % period
            test(sum(steps) == signs*period+value)
            if sum(steps) % period == 0 and signs % 2:
                test(sum(map(abs, steps)) >= period)


if __name__ == "__main__":
    verify_restoration()
    lift()
    print(f"Wilson spatial endpoint: {checks} exact checks passed.")
