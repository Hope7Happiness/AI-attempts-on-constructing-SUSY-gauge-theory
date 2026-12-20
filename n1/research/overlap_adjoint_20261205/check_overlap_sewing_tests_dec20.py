"""Issue #305. Exact translated tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from math import prod

hits = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    hits[name] += 1


def entropy():
    # Exponentiate the entropy inequality after clearing integer denominators.
    for j in range(1, 16):
        p = [j+2, j+4, 3, 5]
        q = [j, 0, 4, j+1]
        w = [Q(j, 5), Q(1, j), Q(13, 7), Q(j+1)]
        left = prod(x**b for x, b in zip(w, q))
        change = prod(Q(b*sum(p), a*sum(q))**b for a, b in zip(p, q) if b)
        right = sum(a*x for a, x in zip(p, w))/sum(p)
        test('entropy and a null atom', left <= change*right**sum(q))
        event = [Q(1), Q(1), Q(sum(p), p[2]), Q(1)]
        normal = sum(a*x for a, x in zip(p, event))/sum(p)
        test('rare input moment', normal == 2-Q(p[2], sum(p)))
        test('rare input inequality', event[2]**q[2] <= change*2**sum(q))


def translations():
    for n in range(8, 42, 2):
        k = n//2
        field = [[(t*t+3*i+2*t*i) % 19 for i in range(5)] for t in range(n)]

        def both(x, a):
            def half(start, sign):
                return sum((j+2)*(x[(start+sign*j) % n][i]+1)**2
                           for j in range(k) for i in range(5))
            return half(a, 1)+half(a-1, -1)

        avg = sum(both(field, a) for a in range(n))
        for h in range(n):
            reflected = [field[(h-t) % n] for t in range(n)]
            test('reflected orientation', both(reflected, 0) == both(field, (h+1) % n))
            shifted = [x[h % 5:]+x[:h % 5] for x in field[h:]+field[:h]]
            test('spatial and temporal mean', sum(both(shifted, i) for i in range(n)) == avg)
        # The complement for the identical before and after join.
        for length in range(2, k+1):
            rest = n-length
            parts = [rest] if rest <= k else [rest//2, (rest+1)//2]
            test('legal complement', all(2 <= x <= k for x in parts))
            for l in range(2, k+1):
                inside = [l, length-2*l, l] if length >= 2*l+2 else [length]
                test('partition volume', sum(parts+inside) == n and len(parts+inside) <= 5)
                test('pressure cancellation', all(2 <= x <= k for x in inside))


def powers():
    for j in range(1, 41):
        tau = Q(1, 2**j)
        d = tau**-5
        test('cut depth', (d-1)*tau**2 >= tau**-3/2)
        test('short count', d*tau**8 == tau**3)
        test('tail in retained norm', tau**5/tau**2 == tau**3)
        for l in range(1, 12):
            test('join log loss', (l*tau**3)*(tau**-3) == l)
            test('squared cost', tau**4*l/tau == tau**3*l)
        h = Q(4**j)
        total = sum(2**k*min(1, h/4**k) for k in range(2*j+5))
        test('two ranges of weighted sum', total <= 3*2**j)


entropy()
translations()
powers()
print(dict(hits))
print('PASS', sum(hits.values()))
