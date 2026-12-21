"""Rational replay of the terminal source exponents and exterior bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod
from random import Random

checks = Counter()
rng = Random(3052122)


def check(tag, result):
    if not result:
        raise AssertionError(tag)
    checks[tag] += 1


def pf(mat, idx):
    if not idx:
        return 1
    return sum((-1)**(j-1)*mat[idx[0]][idx[j]]*pf(mat, idx[1:j]+idx[j+1:])
               for j in range(1, len(idx)) if mat[idx[0]][idx[j]])


def minor_tests():
    for q in range(1, 5):
        for z in combinations_with_replacement((F(0), F(1, 9), F(3, 5), F(1)), q):
            slots = [v for v in z for _ in range(2)]
            a = F(1, 81)
            for h in (0, 2, 4):
                values = [F(0)]*h+slots
                for j in range(len(values)+1):
                    tail = prod(values[j:])
                    if j < h:
                        check("unsaturated forced zeros", tail == 0)
                        continue
                    k = j-h
                    check("floor product", tail*a**k <= 2**q*prod(v*v+a*a for v in z))
                    if k == 1:
                        check("one pair", tail**2 == prod(slots)*prod(slots[2:]))
                    for b in (3, 9, 27):
                        n = 32*b
                        x = F(4, 27)
                        raw = (x/b)**j * prod(v/(2*n) for v in values[j:])
                        scaled = (x/b)**h * (64*x)**k * tail/(2*n)**(2*q)
                        check("thermal scaling", scaled == raw)
                    if len(values) <= 6:
                        for keep in combinations(values, len(values)-j):
                            check("complementary product", prod(keep) <= tail)
    for q, h in ((1, 0), (1, 2), (2, 0)):
        for _ in range(14):
            z = sorted(F(rng.randint(0, 4), 5) for _ in range(q))
            pairs = [0]*h+[u for u in z for _ in range(2)]
            n = 2*len(pairs)
            for j in range(min(3, n//2)+1):
                # A bordered skew matrix evaluates the low exterior minor.
                size = n+2*j
                mat = [[0]*size for _ in range(size)]
                for i, v in enumerate(pairs):
                    mat[2*i][2*i+1] = v
                    mat[2*i+1][2*i] = -v
                rowprod = 1
                for i in range(n, size):
                    for k in range(n):
                        mat[i][k] = F(rng.randint(-2, 2), 7)
                        mat[k][i] = -mat[i][k]
                    rowprod *= sum(mat[i][k]**2 for k in range(n))
                val = pf(mat, tuple(range(size)))
                check("bordered Pfaffian", val**2 <= rowprod*prod(pairs[j:])**2)


def contacts():
    # Pairings of the ordered rows with three disjoint labels.
    def enumerate_pairs(labels):
        if not labels:
            yield (0, 0, 0)
            return
        for k in range(1, len(labels)):
            for smaller in enumerate_pairs(labels[1:k]+labels[k+1:]):
                for tag in range(3):
                    yield tuple(count+(i == tag) for i, count in enumerate(smaller))

    for l in range(5):
        tally = Counter(enumerate_pairs(tuple(range(2*l))))
        for (low, hard, noise), count in tally.items():
            check("all contacts", count == factorial(2*l)//(2**l*factorial(low)*factorial(hard)*factorial(noise)))
            check("mean count", low+hard == l-noise <= l)
            for n in (3, 9, 27):
                check("scaled cost", n**low*n**hard <= n**l)
                if hard:
                    check("first hard difference", F(1, 5)**hard <= F(1, 5))


def scales():
    p = F(7, 18)
    for num in range(200):
        alpha = F(num, 500)
        t = max(F(2, 5), (2-alpha)/(4+p))
        v = min(t-alpha, p*t)
        check("balance", 2*t+v/2 == 1-alpha/2)
        check("positive rate", v == min(F(2, 5)-alpha, 7*(2-alpha)/79) > 0)
        check("two tails", -1+alpha+3*t/2 <= -v and
              -1+alpha/2+(2-p/2)*t <= -v and max(alpha-t, -p*t) == -v)
        for i in range(9):
            kappa = F(7*i, 27*9)
            low = min(F(28, 79)-kappa, F(14, 27)-2*kappa)
            delta = min(v, low)*F(9, 10)
            for l in (1, 2, 7, 12*32**4//2):
                tau = (min(v, low)-delta)/(l+3)
                m = int(kappa/tau)+1
                excess = alpha+2*tau
                check("shrinking window", 0 < tau and m*tau > kappa)
                check("trace slack", excess < F(2, 5))
                check("all powers", delta+l*tau < min(F(2, 5)-excess, 7*(2-excess)/79, low))
    for m in range(1, 16):
        # Closed disjoint intervals with gaps on both sides.
        windows = [(1+F(3*j+1, 3*m), 1+F(3*j+2, 3*m)) for j in range(m)]
        for missing in range(m):
            for mark in range(3):
                heights = [t[mark % 2] if mark < 2 else sum(t)/2
                           for j, t in enumerate(windows) if j != missing]
                check("disjoint closed intervals", [j for j, (s, g) in enumerate(windows)
                      if not any(s <= z <= g for z in heights)] == [missing])
                check("gap count", sum(z <= windows[missing][0] for z in heights) == missing)
    for xi in range(1, 40):
        for theta in range(1, xi):
            exponent = F(xi, 10)
            length = F(theta, 40)
            for j, h in product(range(7), (0, 2, 4)):
                raw = (4*length-4)*(h+j)-h+(4-exponent)*j
                check("suffix power", raw == (4*length-5)*h-j*(exponent-4*length))
                if j+h:
                    check("strict suffix gain", raw < 0)


if __name__ == "__main__":
    minor_tests()
    contacts()
    scales()
    for key, value in sorted(checks.items()):
        print(key, value)
    print("PASS", sum(checks.values()), "exact assertions")
