"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from itertools import chain
from fractions import Fraction as Q

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def test_partition(n, k):
    lengths = [k]*(n//k)
    if n % k == 1:
        lengths[-1] += 1
    if n % k > 1:
        lengths.append(n % k)
    count = lengths.count(k)
    tick('admissible partition', min(lengths) >= 2 and sum(lengths) == n)
    tick('surviving lengths', 4*count*k >= n)
    if n > 100:
        return
    starts = Counter()
    signs = [((i*i+23*i+11) % 29)-13 for i in range(n)]
    total = 0
    for x in range(n):
        curr = x
        covered = []
        for y in lengths:
            if y == k:
                starts[curr] += 1
                total += signs[curr]
            covered.append([(curr+h) % n for h in range(y)])
            curr = (curr+y) % n
        if sorted(chain.from_iterable(covered)) != list(range(n)):
            raise AssertionError('coverage')
    tick('multiplicities', starts == Counter({i: count for i in range(n)}))
    tick('signed budget', total == count*sum(signs))


def test_splits(k, d):
    splits = range((k+2)//3, 2*k//3+1)
    for lengths in ([j-d for j in splits], [k-j-d for j in splits]):
        tick('one copy per length', len(set(lengths)) == len(splits))
        tick('central fifths', 5*min(lengths) >= k and 5*max(lengths) <= 4*k)
    full = 2*k+2
    for j in (splits[0], splits[-1]):
        for off in (d, j):
            tick('offset permutation', {(i+off) % full for i in range(full)}
                 == set(range(full)))


for period in range(4, 320, 2):
    for side in (4, 6, 8, 32, 96, 288):
        area = side**3
        powers = (area-1, 3*(period-1)*area, 2*(area-side**2))
        tick('combined power', sum(powers) == 3*period*area-2*side**2-1)
        tick('lost power per slice', (2*side**2+2)*side <= 3*area)
    for length in range(2, period//2+1):
        test_partition(period, length)
for length in range(20, 255):
    for depth in {1, length//20}:
        test_splits(length, depth)
for h in range(1, 60):
    tick('geometric count integral', sum(Q(i, 2**i) for i in range(1, h+1)) ==
         2-Q(h+2, 2**h))
print(dict(hits))
print("PASS", sum(hits.values()))
