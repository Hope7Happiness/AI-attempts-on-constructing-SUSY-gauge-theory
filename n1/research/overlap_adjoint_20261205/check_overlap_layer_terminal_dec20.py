"""Issue #305. Original ternary paths and absolute costs. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

hits = Counter()


def tick(key, flag):
    if not flag:
        raise AssertionError(key)
    hits[key] += 1


def path(b, x):
    y = [0]*4
    s = b//3
    while s:
        for i in range(4):
            for _ in range((x[i]//s % 3)*s):
                if i != 3:
                    yield s, i, tuple(y)
                y[i] += 1
        s //= 3
    tick('all endpoints', tuple(y) == x)


def turn(i, v):
    x, y, z = v
    return [(x, y, z), (-y, x, z), (x, -z, y), (z, y, -x)][i % 4]


def mult(seq, v):
    for i in reversed(seq):
        v = turn(i, v)
    return v


for b, times in [(3, range(3)), (9, range(9)), (27, [23])]:
    for t in times:
        prefixes = {}
        count = Counter()
        for x in product(range(b), repeat=3):
            p = list(path(b, (*x, t)))
            for j, (s, i, y) in enumerate(p):
                k = s, i, y[:3]
                count[k] += 1
                tick('unique prefix', prefixes.setdefault(k, p[:j+1]) == p[:j+1])
            if b <= 9:
                before = [(i+sum(y)+y[3]) % 4 for s, i, y in p]
                on_slice = [(i+sum(y[:3])+2*t) % 4 for s, i, y in p]
                v = (1, 2, 7)
                true = mult(before, v)
                rec = list(mult(on_slice, v))
                for j in range(len(p)):
                    suffix = mult(on_slice[j+1:], v)
                    left = mult(before[:j+1], suffix)
                    right = mult(before[:j]+[on_slice[j]], suffix)
                    for l in range(3):
                        rec[l] += left[l]-right[l]
                tick('ordered suffix', tuple(rec) == true)
        s = b//3
        while s:
            visits = sum(n for (w, _, _), n in count.items() if w == s)
            tick('visits', visits == 3*s*b**3)
            tick('weight squared', Q(3*visits, b**3)**2/(b*s) <= Q(18**2*s, b))
            s //= 3
        prefixes.clear()

for weights in product(range(1, 4), repeat=3):
    for coeff in product(range(-2, 3), repeat=3):
        a = sum(Q(c*c, w) for c, w in zip(coeff, weights))
        x, y = (2, -1, 4), (-1, 0, 3)
        actual = sum(c*i for c, i in zip(coeff, x))**2+sum(c*i for c, i in zip(coeff, y))**2
        major = sum(w*(i*i+j*j) for w, i, j in zip(weights, x, y))
        tick('positive sum', actual <= a*major)
for n in range(96, 1201):
    v = n**4
    tick('energy tilt', Q(n**6, n*n) == v)
    tick('Haar power', 27*(n-1)*n**3-3*(3*v+1) >= 16*v)
    tick('contact', Q(n+1, 2*n)*(1+Q(2, n+1)) == Q(n+3, 2*n))
print(dict(hits))
print('PASS', sum(hits.values()))
