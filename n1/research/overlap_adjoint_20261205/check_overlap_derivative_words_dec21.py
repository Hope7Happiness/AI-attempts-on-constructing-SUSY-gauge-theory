"""Finite rational checks for derivative-weighted transport, Issue 305."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

counts = Counter()
rng = Random(3052115)


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    counts[label] += 1


def shrinking_time():
    for a in range(1, 12):
        eps = F(a, 13)
        eta = eps / 9
        for j in range(1, 22):
            for bump in range(j+1):
                for ratio in range(j-bump+1):
                    amp = j-bump-ratio
                    cost = 2*eta*(bump+ratio)+eta*amp-j*eps/2
                    check("three derivative costs", cost <= j*(2*eta-eps/2) < -j*eps/4)
        for power in (1, 4, 17, 376):
            order = 1+int(power/(eps/2-2*eta))
            check("power loss", power + order*(2*eta-eps/2) < 0)
    # abs(t/t0)<=1/2. The endpoint estimate uses the lower Taylor
    # bound exp(u/2)>=u^j/(2^j j!) for u=t0*abs(v).
    from math import factorial
    for j in range(10):
        for time in (F(1), F(1, 8), F(1, 999)):
            for v in (0, 1, 9, 123, 890000):
                u = time*v
                lower = sum((u/2)**k/factorial(k) for k in range(j+1))
                check("endpoint", (time*(1+v))**j <= 4**j*factorial(j)*lower)


def residue_counts():
    # The inverse speeds are sums of an ordinary positive weight and
    # an eighteenth power so the p=7/18 cost is an exact integer.
    for r in (3, 9, 27):
        n = 2*r
        transverse = list(product(range(r), repeat=3))
        for trial in range(3):
            ordinary = collar = qualifying = 0
            for triple in transverse:
                which = (sum(triple)+trial) % 7
                # Evaluate all possible longitudinal starting positions.
                raw = [rng.randint(1, 3) for _ in range(n)]
                face = [1]*n
                start = rng.randrange(n)
                if which in (1, 2, 3):
                    for j in range(start, start+r):
                        if which == 1 or (which == 3 and j % 2):
                            raw[j % n] = 4*r
                        else:
                            face[j % n] = 2
                ordinary += sum(raw)
                collar += sum(v**7 for v in face)
                weight = [a+c**18 for a, c in zip(raw, face)]
                speed = [F(1, d) for d in weight]
                length = sum(speed[:r])
                shortest, chosen = length, 0
                for k in range(1, n):
                    length += speed[(k+r-1) % n]-speed[k-1]
                    if length < shortest:
                        shortest, chosen = length, k
                if shortest <= 1:
                    qualifying += 1
                    interval = [(chosen+t) % n for t in range(r)]
                    large = [j for j in interval if 2*weight[j] >= r]
                    check("half the links", 2*len(large) >= r)
                    check("split weight", all(4*raw[j] >= r or 4*face[j]**18 >= r for j in large))
            # Clear the rational exponent from
            # r*qualifying/2 <= 4*ordinary/r + collar*(4/r)^(7/18).
            left = max(0, F(r*qualifying, 2)-F(4*ordinary, r))
            check("two simultaneous tails", left**18*r**7 <= collar**18*4**7)
            check("residue fraction", 0 < qualifying <= r**3)


def origin_product():
    for side in (3, 9):
        for trial in range(6):
            triples = list(product(range(side), repeat=3))
            marks = [{t: rng.choice((1, 1, 1, 3, side)) for t in triples}
                     for _ in range(4)]
            for l in (1, 2, 3, 7):
                values = [[] for _ in range(4)]
                joint = 0
                for s in product(range(side), repeat=4):
                    row = [marks[i][s[:i]+s[i+1:]]**l for i in range(4)]
                    joint += prod(row)
                    for i, v in enumerate(row):
                        values[i].append(v**3)
                check("four projections", joint**3*side**4 <= prod(sum(t) for t in values))


def tree(site, side):
    y = [0]*4
    route = []
    while side > 1:
        side //= 3
        for i in range(4):
            for _ in range(site[i]//side % 3*side):
                y[i] += 1
                route.append(tuple(y))
    return route


def suffix():
    for side in (3, 9, 27):
        for _ in range(3500):
            x = tuple(rng.randrange(side) for _ in range(4))
            y = tuple(rng.randrange(side) for _ in range(4))
            u, v = tree(x, side), tree(y, side)
            j = sum(a == b for a, b in zip(u, v))
            check("prefix", u[:j] == v[:j])
            length = rng.randint(1, 3*side)
            speed = {k: rng.choice((1, 4, 8, 16, 32)) for k in set(u+v)}
            l = rng.randint(1, 9)
            valid = all(len(route) < length or sum(speed[k] for k in route[-length:]) > 16*l
                        for route in (u, v))
            dist = sum(speed[k] for k in u[j:]+v[j:])
            if valid and dist <= 12*l:
                check("two short branches", max(len(u), len(v))-j < length)
                check("mask diameter", sum(abs(a-b) for a, b in zip(x, y)) <= 2*length)


def powers():
    p = F(7, 18)
    for i in range(101):
        alpha = F(i, 101)
        for l in range(1, 13):
            exps = []
            for v, u in ((1, alpha), (p, 0)):
                cut = (4+u)/(4+v)
                high = max(3*l*cut, 3*l-v+u)
                check("endpoint crossing", high == (3*l*cut if l == 1 else 3*l-v+u))
                for t in (F(0), cut/2, cut, (1+cut)/2, F(1)):
                    check("ternary envelope", 3*l*t+min(0, 4+u-(4+v)*t) <= high)
                exps.append(4*l-F(4, 3)*high)
            expected = 4*min((1-alpha)/5, p/(4+p)) if l == 1 else F(4, 3)*min(1-alpha, p)
            check("competing tails", min(exps) == expected > 0)
            if alpha <= F(2, 5):
                check("physical powers", expected == (F(28, 79) if l == 1 else F(14, 27)))


if __name__ == "__main__":
    shrinking_time()
    residue_counts()
    origin_product()
    suffix()
    powers()
    for item, value in sorted(counts.items()):
        print(item, value)
    print("PASS", sum(counts.values()), "exact assertions")
