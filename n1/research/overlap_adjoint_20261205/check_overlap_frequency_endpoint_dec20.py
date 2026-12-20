"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from sympy import Matrix, diag, Rational as R

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


for i in range(1, 37):
    b = 3**i
    n = 32*b
    v, area = n**4, n**3
    tick('endpoint scale', area**4 == v**3)
    tick('tail test', (n*n)**15 <= n**44)
    tick('area term', (n*n*(1+n.bit_length()))**15 <= n**44)
    tick('dyadic stop', n*n <= 1 << (n*n-1).bit_length() < 2*n*n)
    tick('normalized rank', 12*32**4 <= 12*v)
    tick('contact scalar', Q(b-1, 2*b)*(1+Q(2, b-1)) == Q(b+1, 2*b))
    for j in (1, 2, 4, 15, 27):
        z = Q(1, 2**j)
        tick('power cancellation', ((1+z)*area)**4/v**3 == (1+z)**4)
for i in range(2, 36):
    height = i**3
    vals = [0, 1, 2, 7, i, 2*i, 3*i]
    for off in (1, 2, 3, 4, 5):
        vals.append(i+off)
        count = sum(j**3 > height for j in vals)
        endpoint = i**4*count
        terms = sum(((j+1)**4-j**4)*sum(v > j for v in vals)
                    for j in range(i, max(vals)))
        tick('endpoint layer identity', endpoint+terms ==
             sum(v**4 for v in vals if v > i))
        tick('rank charge', count*height <= sum(max(2*v**3-height, 0) for v in vals))
for d in (4, 8, 12, 16):
    for b in (3, 9, 27):
        v = R(2, b-1)
        c = R(b-1, 2*b)
        # Four zero slots and the rest equal to one on this finite model.
        df = diag(*([0]*4+[1]*(d-4)))
        charge = diag(*([Matrix([[0, 1], [-1, 0]])]*(d//2)))
        for r in range(0, d+1, 2):
            p = diag(*([1]*r+[0]*(d-r)))
            lifted = df+v*p
            skew = charge*lifted
            tick('skew lift', skew.T == -skew)
            tick('counted zeros', lifted.rank() == d-4+min(r, 4))
            tick('physical saturation', lifted.det() ==
                 (v**4*(1+v)**(r-4) if r >= 4 else 0))
            tick('Majorana square', skew.det() == lifted.det())
            tick('terminal factor', c**r*skew.det() ==
                 ((c*v)**4*(c*(1+v))**(r-4) if r >= 4 else 0))
for j in range(1, 96):
    beta = 2**(15*j)
    tick('surface decay power', (Q(1+15*j, 2**j))**15*beta == (1+15*j)**15)
    tick('dyadic union', sum(Q(i+1, 2**i) for i in range(j)) < 4)
print(dict(hits))
print("PASS", sum(hits.values()))
