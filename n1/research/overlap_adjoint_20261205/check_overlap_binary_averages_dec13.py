"""Binary averages, exact word expansion and row fourth moments."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


# One-dimensional laws with any subset of the binary positions removed.
for n in range(1, 9):
    full = 2**n
    for mask in range(full):
        kept = [i for i in range(full) if i & mask == 0]
        law = Counter(x-y for x in kept for y in kept)
        check('total', sum(law.values()) == len(kept)**2)
        check('conditioning', max(law.values())*full <=
              2**mask.bit_count()*len(kept)**2)
        if mask == 0:
            check('triangle', all(law[u] == full-abs(u) for u in range(-full, full)))
            check('normalization', sum(x*x for x in law.values()) ==
                  (2*full**3+full)//3)

# Integral group algebra on two noncommuting unitary shifts,
# with 4P and 2W as the two unnormalized Laurent polynomials.
def combine(x, y):
    w = list(x)
    for a in y:
        if w and w[-1] == -a:
            w.pop()
        else:
            w.append(a)
    return tuple(w)


def add(x, y, c=1):
    r = defaultdict(int, x)
    for k, v in y.items():
        r[k] += c*v
    return {k: v for k, v in r.items() if v}


def multiply(x, y):
    r = defaultdict(int)
    for a, u in x.items():
        for b, v in y.items():
            r[combine(a, b)] += u*v
    return {k: v for k, v in r.items() if v}


def shift(i, h, sign):
    return {(): 2, (i,)*h: sign, (-i,)*h: sign}


def expand(i, j, factors):
    w = shift(i, 2**j, -1)
    if not factors:
        return w
    a, k = factors[0]
    p = shift(a, 2**k, 1)
    if i == a and k == j:
        return expand(i, j+1, factors[1:])
    comm = add(multiply(w, p), multiply(p, w), -1)
    for b, r in factors[1:]:
        comm = multiply(comm, shift(b, 2**r, 1))
    return add(comm, multiply(p, expand(i, j, factors[1:])))


for n in range(1, 5):
    factors = [(i, j) for j in range(n) for i in (1, 2)]
    for i, k in product((1, 2), range(n)):
        x = shift(i, 2**k, -1)
        check('same run', multiply(x, shift(i, 2**k, 1)) == shift(i, 2**(k+1), -1))
        for a, j in factors:
            x = multiply(x, shift(a, 2**j, 1))
        check('commute all', x == expand(i, k, factors))

# Isometric shift of an array of two-component rows (with a rotation).
def norm4(rows):
    return sum((a*a+b*b)**2 for a, b in rows)


def shifted(rows):
    return [(-y, x) for x, y in rows[1:]+rows[:1]]


def half(x, y, sign):
    return [((a+sign*c)/2, (b+sign*d)/2) for (a, b), (c, d) in zip(x, y)]


for vals in product(range(-2, 3), repeat=4):
    x = [(F(vals[0]), F(vals[1])), (F(vals[2]), F(vals[3])), (F(1), F(0))]
    y = shifted(x)
    a, b = half(x, y, 1), half(x, y, -1)
    check('shift', norm4(x) == norm4(y))
    d = norm4(x)-norm4(a)-norm4(b)
    check('fourth power', 0 <= d and d*d <= 36*norm4(a)*norm4(b))
    # Row Gram deficit for the mean of two planar rotations.
    for p, q, h in ((3, 4, 5), (5, 12, 13), (0, 1, 1), (-1, 0, 1)):
        c, s = F(p, h), F(q, h)
        t = F(vals[0]+2, 4)
        loss = 1-((1-t+t*c)**2+(t*s)**2)
        check('row contraction', 0 <= loss <= t*((1-c)**2+s*s))
        check('fluctuation', loss == t*(1-t)*((1-c)**2+s*s))

for j in range(21):
    for n in range(j, 42):
        b = n-j
        check('squared loss', F(2**b, 16**b) == F(1, 8**b))
        check('square sum weight', F(2**(2*n), 8**b*2**(2*j)) == F(1, 2**b))
print('Overlap binary averages:', sum(checks.values()), 'exact checks passed')
