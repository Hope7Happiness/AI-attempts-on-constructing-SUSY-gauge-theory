"""Exact diagnostics for the two Wilson pressures, issue 270."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1

def repetition():
    # Each cell has two states. The second has positive probability
    # at +u but can contribute negatively at -u.
    for den, sign, mult in product(range(6, 19), (-1, 0, 1), (1, 2, 3)):
        fail = F(1, den)
        good = 1-fail
        minus = (good*mult, fail*sign)
        total = sum(minus)
        d = max(fail, abs(minus[1])/total)
        test('positive total', total > 0 and d < F(1, 2))
        for M in (1, 2, 4, 8, 16, 32, 64):
            expanded = sum(comb(M, j)*minus[0]**(M-j)*minus[1]**j
                           for j in range(M+1))
            test('signed binomial', expanded == total**M)
            test('two sided triangle', (1-d)**M <=
                 minus[0]**M/expanded <= (1+d)**M)
            test('plus root', good**M >= (1-d)**M)
            if sign < 0:
                test('naive deletion fails', expanded < minus[0]**M)
            for j in (0, 1, M//2, M):
                test('specified cells', fail**j*(fail+good)**(M-j) <= d**j)
            old = (1-d)**M
            for rare in (F(0), old/5, old/2):
                test('intersection', good**M-rare >= old/2)
                test('signed lower', expanded >=
                     mult**M*(good**M-rare)/(1+d)**M >=
                     mult**M*((1-d)/(1+d))**M/2)
        test('many cells', 64*d > 1)


def moment():
    for i, j, k in product(range(1, 5), repeat=3):
        pure = (F(i, i+j+k), F(j, i+j+k), F(k, i+j+k))
        pos = (F(1, i), F(3, j), F(k+2))
        mass = sum(x*y for x, y in zip(pure, pos))
        law = [x*y/mass for x, y in zip(pure, pos)]
        for t in (F(1, 32), F(1, 8)):
            for r in (-1, 0, 1):
                pairs = [(pos[0]/2, F(3)), (pos[1], F(1)), (pos[2], r*t)]
                minus = [prod(vals) for vals in pairs]
                clip = [prod(max(abs(a), t) for a in vals) for vals in pairs]
                z = sum(x*y for x, y in zip(pure, minus))
                test('oriented mass', z > 0)
                for vals, c, p in zip(pairs, clip, minus):
                    test('regularize', abs(p) <= c and
                         c*c <= prod(a*a+t*t for a in vals))
                    if min(map(abs, vals)) >= t:
                        test('gap case', c == abs(p))
                center = F(19, 13)
                for power in (0, 1, 2, 5):
                    val = [b**(1-power)*(c/center)**power
                           for b, c in zip(pos, clip)]
                    rare = law[2]*(clip[2]/(pos[2]*center))**power
                    test('pure powers', pure[2]*val[2]/mass == rare)
                    test('exception', rare**2*mass**2 <=
                         pure[2]*sum(w*v*v for w, v in zip(pure, val)))
                    full = sum(w*v for w, v in zip(pure, val))/mass
                    uncentered = sum(w*(c*mass/(b*z))**power
                                     for w, c, b in zip(law, clip, pos))
                    test('center cancels', full/(z/(mass*center))**power ==
                         uncentered)


def periods():
    for i in range(36, 145):
        power = F(1, 2)+F(i-36, 108*18)
        test('inverse square', F(8, 5) > 2*power)
        test('pressure error', 2 > 1+F(1, 2000)+power > F(4, 5))
        test('test cells', F(1, 9) < F(1, 3) and power/2 < F(1, 3))
        test('second moment', F(4, 3)-F(221, 220) < 1)
        side = 1 << ((i+2)//3)
        chart = 1 << (i//9)
        test('chart', side % chart == 0 and
             2**i <= side**3 < 8*2**i)
        for N in (2*side, 2*side+1, 14*side-3, side**3+7):
            larger = 2*side*((N+2*side-1)//(2*side))
            test('even', larger % (2*side) == 0 and N <= larger < N+2*side)
            test('surface', abs(F(1, N)-F(1, larger)) <= F(1, N))


if __name__ == "__main__":
    repetition()
    moment()
    periods()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
