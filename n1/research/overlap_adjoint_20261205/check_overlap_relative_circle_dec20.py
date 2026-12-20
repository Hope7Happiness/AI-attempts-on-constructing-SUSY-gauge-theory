"""Issue #305. Finite complementary partitions and diagonal projections.
Li Botao, operator. OpenAI Codex GPT-6. Exact finite identities only.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, factorial
from sympy import I, Matrix, QQ_I, Rational as R, eye, expand, zeros

hits = Counter()


def tick(tag, condition):
    if not condition:
        raise AssertionError(tag)
    hits[tag] += 1


def det(x):
    return QQ_I.to_sympy(x.applyfunc(expand).to_DM().convert_to(QQ_I).det())


def sq(x):
    return expand(x*x.conjugate())


def parts(q, d, left):
    if q == 1:
        yield (tuple(left),)
        return
    for subset in combinations(left, d):
        for tail in parts(q-1, d, [k for k in left if k not in subset]):
            yield (subset,)+tail


def lists():
    for q, d in ((2, 3), (3, 2), (4, 2), (5, 1), (6, 1)):
        n = q*d
        x = [Matrix(d, d, lambda k, h: R((k+2*h+i) % 5-2, 3)+
                    I*R((k+h+i) % 3-1, 5)) for i in range(q)]
        rows = [eye(n)[i*d:(i+1)*d, :]+Matrix.hstack(*([x[i]]*q)) for i in range(q)]
        expected = det(eye(d)+sum(x, zeros(d)))
        tick('cycle', det(Matrix.vstack(*rows)) == expected)
        values, norms = [], []
        for i in range(q):
            entries = {}
            counts = Counter()
            w = defaultdict(int)
            for subset in combinations(range(n), d):
                k = sum(j//d != i for j in subset)
                m = det(rows[i].extract(range(d), subset))
                entries[subset] = (k, m)
                counts[k] += 1
                w[k] += sq(m)
                omitted = [j for j in range(d*i, d*(i+1)) if j not in subset]
                tick('outgoing duplication', len(list(product(
                    [a for a in range(q) if a != i], repeat=len(omitted)))) ==
                    (q-1)**k)
            for k in range(d+1):
                tick('list sizes', counts[k] == comb(d, k)*comb((q-1)*d, k))
            values.append(entries)
            norms.append(w)
        buckets, counts = defaultdict(int), Counter()
        for partition in parts(q, d, list(range(n))):
            seq = sum(partition, ())
            neg = sum(a > b for i, a in enumerate(seq) for b in seq[i+1:])
            val = (-1)**neg
            edges = {(i, j): set() for i in range(q) for j in range(q) if i != j}
            kk = []
            for j, subset in enumerate(partition):
                k, m = values[j][subset]
                val *= m
                kk.append(k)
                for idx in subset:
                    if idx//d != j:
                        edges[idx//d, j].add(idx)
            for i in range(q):
                out = set().union(*(s for (a, b), s in edges.items() if a == i))
                inc = set().union(*(s for (a, b), s in edges.items() if b == i))
                own = set(range(d*i, d*(i+1)))
                tick('edge recovery', (own-out) | inc == set(partition[i]))
                tick('two edge ends', len(out) == len(inc) == kk[i])
            buckets[tuple(kk)] += val
            counts[tuple(kk)] += 1
        tick('all partitions', sum(counts.values()) == factorial(n)//factorial(d)**q)
        tick('signed contraction', expand(sum(buckets.values())-expected) == 0)
        for ks, v in buckets.items():
            bound = (q-1)**sum(ks)
            for i, k in enumerate(ks):
                bound *= norms[i][k]
            tick('network norm', sq(v) <= bound)


def sample():
    for n in (3, 4, 6):
        for h in range(1, min(n, 4)+1):
            a = Matrix(n, h, lambda i, j: i**j+(I if j and i == j else 0))
            p = (a*(a.H*a).inv()*a.H).applyfunc(expand)
            tick('orthogonal', p.H == p and (p*p-p).applyfunc(expand).is_zero_matrix)
            lev = [n*p[i, i] for i in range(n)]
            tick('leverage', sum(lev) == n*h)
            for q in (2, 3, 4, 6):
                f = [Matrix([I**(i+k)*(1+i+k) for i in range(n)]) for k in range(q)]
                low = [(p*w).applyfunc(expand) for w in f]
                top = [sum(map(sq, w))/n for w in f]
                norms = [sum(map(sq, w))/n for w in low]
                for v, w in zip(norms, top):
                    tick('projection contraction', v <= w)
                for i in range(n):
                    point, average = 1, 1
                    for k in range(q):
                        point *= sq(low[k][i])
                        average *= norms[k]
                    tick('product evaluation', point <= lev[i]**q*average)
                # Integer powers test the exact exponent 2/q at perfect powers.
                for v, w in product(range(5), repeat=2):
                    tick('subadditive power', (v**q+w**q)**2 <= (v**2+w**2)**q)
                if n >= q:
                    tuples = list(product(range(n), repeat=q))
                    good = sum(len(set(indices)) == q for indices in tuples)
                    tick('without replacement', good == factorial(n)//factorial(n-q))


if __name__ == '__main__':
    lists()
    sample()
    print(dict(hits))
    print('PASS', sum(hits.values()))
