"""Integer paths and exact rational inequalities for the first coarse index."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def walk(x, path, n):
    x = list(x)
    phase = 1
    for step in path:
        i = abs(step)-1
        x[i] += 1 if step > 0 else -1
        if not 0 <= x[i] < n and i == 3:
            phase *= -1
        x[i] %= n
    return tuple(x), phase


def backwards(path):
    return [-i for i in reversed(path)]


def words():
    maxima = [0]*4
    for r in product((-1, 0, 1), repeat=4):
        steps = [(j+1)*d for j, d in enumerate(r) if d]
        for mu in range(1, 5):
            a = [x for x in steps if abs(x) < mu]
            b = [x for x in steps if abs(x) > mu]
            s = list(r)
            s[mu-1] = (s[mu-1]+2) % 3-1
            out = [(j+1)*d for j, d in enumerate(s) if d]
            cross = r[mu-1] == 1
            word = steps+[mu]+backwards(out)
            if cross:
                check(word == a+[mu]+b+[mu]+backwards(b)+[mu]+backwards(a))
            swaps = 0
            i = len(steps)
            for _ in b:
                check(word[i] == mu and abs(word[i-1]) != mu)
                word[i-1], word[i] = word[i], word[i-1]
                i -= 1
                swaps += 1
            if cross:
                check(word[i+1:i+1+2*len(b)] == b+backwards(b))
                del word[i+1:i+1+2*len(b)]
                for j in range(len(a)-1, -1, -1):
                    for k in range(j, j+3):
                        check(word[k+1] == mu and abs(word[k]) < mu)
                        word[k], word[k+1] = word[k+1], word[k]
                        swaps += 1
            reduced = []
            for step in word:
                if reduced and reduced[-1] == -step:
                    reduced.pop()
                else:
                    reduced.append(step)
            check(reduced == [mu]*3*cross)
            maxima[mu-1] = max(maxima[mu-1], swaps)
            for n in (6, 12):
                for root in product((0, n-3), repeat=4):
                    x, p = walk(root, steps, n)
                    y, q = walk(x, [mu], n)
                    next_root, _ = walk(root, reduced, n)
                    z, t = walk(next_root, out, n)
                    check(z == y)
                    check(p*q*t == walk(root, reduced, n)[1])
                    check(q == (-1 if mu == 4 and x[3] == n-1 else 1))
    check(maxima == [3, 5, 7, 9])
    check(F(2*sum(maxima), 120) == F(2, 5))
    check((F(2, 5)+F(3, 10))**2 < F(1, 2))
    check(8*F(3, 40) == 2*F(3, 10))


def series():
    for lam in (F(3, 10), F(1, 2), F(1), F(7, 2), F(699, 100), F(7)):
        q = 1-(lam/7)**2
        check(0 <= q <= 1-F(9, 4900))
        s = F(0)
        for j in range(91):
            a = F(comb(2*j, j), 4**j)
            check(F(comb(2*j+2, j+1), 4**(j+1)) <= a)
            s += lam/7*a*q**j
            check(0 <= 1-s <= q**(j+1))
            check(1-s <= (1-F(9, 4900))**(j+1))


def marks():
    for sig in combinations_with_replacement(
            (F(0), F(1, 19), F(1, 6), F(1, 2), F(1)), 7):
        coeff = [F(1)]
        for s in sig:
            coeff = [s*s*x+(1-s*s)*y for x, y in zip(coeff+[0], [0]+coeff)]
        zeros = sig.count(0)
        check(all(c == 0 for c in coeff[:zeros]))
        check(coeff[zeros] == prod(s*s for s in sig if s))
        for beta in (2, 5, 23):
            u = F(1, beta)
            clipped = prod(max(u, s)**2 for s in sig)
            for j, c in enumerate(coeff):
                check(c <= comb(len(sig), j)*prod(s*s for s in sig[j:]))
                for cutoff in (1, 3, 100):
                    marked = c*prod(min(cutoff, max(1, u/s) if s else cutoff)**2
                                    for s in sig[j:])
                    check(marked <= comb(len(sig), j)*beta**(2*j)*clipped)


if __name__ == "__main__":
    words()
    series()
    marks()
    print("overlap coarse index:", count, "exact assertions passed")
