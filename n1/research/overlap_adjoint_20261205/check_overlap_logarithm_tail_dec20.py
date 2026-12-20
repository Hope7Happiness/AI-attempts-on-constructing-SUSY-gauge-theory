"""Issue #305. Exact tests of shifted singular slots and the log tail.
Li Botao, operator. OpenAI Codex GPT-6. No gauge sampling.
"""
from collections import Counter
from fractions import Fraction as R
from itertools import combinations_with_replacement, permutations, product
from math import prod
from sympy import Matrix, diag, eye, I, expand, Rational

hits = Counter()


def check(label, truth):
    if not truth:
        raise AssertionError(label)
    hits[label] += 1


def slots():
    for n in (2, 3, 4, 6):
        for v in combinations_with_replacement((R(0), R(1, 7), R(3, 5), R(1)), n):
            for r in range(min(n, 3)+1):
                for m, cut in product((R(0), R(1, 17), R(1, 3), R(1)),
                                      (R(1, 31), R(1, 5))):
                    w = max(cut, m)
                    a = [m*m+(1-m*m)*x for x in v]
                    b = [w*w+(1-w*w)*x for x in v]
                    # Worst upper comparison in the squared singular slots.
                    y = a[r:]+[4]*r
                    check('interlaced clip fourth power',
                          prod(max(x, cut**2) for x in y)*cut**(2*r) <= 4**r*prod(b))
                    lift = a[r:]+[1]*r
                    check('deleted slot realization', prod(lift) == prod(a[r:]))
                    if not prod(a) and prod(lift):
                        check('lift retained at zero', r > 0 and prod(b) > 0)
    for t in (Rational(1, 7), Rational(1, 3), Rational(4, 5)):
        # D is singular, the rank-one update is nonnormal.
        x = diag(0, 1, 1)
        for a in (1, I, 1+I):
            e = Matrix([[t, t*a, 0], [0, 0, 0], [0, 0, 0]])
            z = x+e
            check('rank', e.rank() == 1)
            check('nonnormal', z.H*z != z*z.H)
            check('zero to regular', x.det() == 0 and z.det() == t)
            for s in (0, 1):
                h = z.H*z
                # One singular slot one, the other two straddle it.
                check('rank interlacing', expand((h[:2,:2]-eye(2)).det()) < 0)
                check('positive contraction', expand((h[:2,:2]+s*eye(2)).det()) > 0)


def powers():
    for a, b in product(range(1, 16), repeat=2):
        p = R(a, b)
        check('surface threshold', (3*a < 4*b) == (3*p-4 < 0))
        if 1 <= p < R(4, 3):
            check('exception dominates volume tail', 4*b > 3*a and 4*b <= 4*a)
    for u in (1, 2, 4, 8, 16):
        for x in combinations_with_replacement(range(0, 31, 3), 4):
            tail = sum(max(0, i-u) for i in x)
            high = [i for i in x if i > 2*u]
            check('tail count', len(high)*u <= tail)
            check('endpoint one', sum(high) <= 2*tail)
            check('largest slot', max(x) <= u+tail)
            count = sum((2*v+1)*sum(i > v for i in x) for v in range(2*u, 31))
            check('discrete layer identity', sum(i*i for i in high) ==
                  (2*u)**2*len(high)+count)


def words():
    steps = (1, 2, -1, -2)
    for v in (steps, steps+(3, -3), (1, -1, 1, -1, 4, -4)):
        for w in set(permutations(v)):
            check('closed displacement', all(w.count(k) == w.count(-k)
                                              for k in range(1, 5)))
            reordered = list(w)
            change = 0
            for i in range(len(w)):
                for j in range(len(w)-1):
                    if abs(reordered[j]) > abs(reordered[j+1]):
                        reordered[j], reordered[j+1] = reordered[j+1], reordered[j]
                        change += 1
            check('adjacent swaps', change <= len(w)*(len(w)-1)//2)
            stack = []
            for step in reordered:
                if stack and step == -stack[-1]:
                    stack.pop()
                else:
                    stack.append(step)
            check('reverse cancellations', not stack)
            for origin in (0, 7, 15):
                cur, sign = origin, 1
                for step in w:
                    if abs(step) == 4:
                        y = cur+(1 if step == 4 else -1)
                        sign *= -1 if not 0 <= y < 16 else 1
                        cur = y % 16
                check('spin seam', sign == 1 and cur == origin)


if __name__ == '__main__':
    slots()
    powers()
    words()
    print(dict(hits))
    print('PASS', sum(hits.values()))
