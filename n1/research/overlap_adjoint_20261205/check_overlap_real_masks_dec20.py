"""Exact checks for the overlap masks in Issue #305.
Li Botao, OpenAI Codex GPT-6 /root. The fixtures do not replace Haar estimates.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

checks = Counter()


def check(label, truth):
    if not truth:
        raise AssertionError(label)
    checks[label] += 1


def mass_balance():
    # ell and larger L are kept independent, as in the upper comparisons.
    for v in (1, 16, 32**4, 96**4, (32*3**20)**4):
        for k, r, ell, extra, er in product(
                (1, 5, v, 4*v), (0, 1, v, 12*v), (1, 4, 30),
                (0, 10, 4000), (1, 2, 10)):
            if k > 4*v:
                continue
            big = ell+extra
            x = Q(v*ell, k*big)
            y = Q(v*er, r) if r else x+1
            u = max(Q(1), min(x, y))
            c1, c2 = v*k*ell*big, v*r*er
            check('rank costs', r*r*u <= 12*c2)
            if u > 1:
                check('mask costs', (k*big)**2*u <= c1)
                check('reciprocal', v*v*(ell if x <= y else er)**2/u
                      == (c1 if x <= y else c2))
            else:
                check('cap', v*v <= max(c1, c2) and k*big*u == k*big)
    # Omitting the linear term need not bound the payment at t=1.
    for j in range(2, 32):
        v = j**4
        check('large mask', (v*j)**2 > v*v*j)
        check('endpoint', (j**3)**4 == v**3)
        check('rank absorbed', (v*j)**15 <= j**88)
    for s, h in product(range(1, 33), range(1, 12)):
        # If u>=4*C*t*T0 and log(1+J)<=u/(4*C*t) then deficit >= u/2.
        u = 4*s*h
        check('tail split', u-s*(h+Q(u, 4*s)) == Q(u, 2))
        check('tail stop', (1+h) <= 2**h)


def incident_sets():
    # Periodic plaquettes in a fixed two-plane with independent binary links.
    # The internal weight couples all four links in their cyclic order.
    n = 9

    def face(i, j):
        return ((i, j, 0), ((i+1) % n, j, 1),
                (i, (j+1) % n, 0), (i, j, 1))

    sets = {(i, j): face(i, j) for i in range(n) for j in range(n)}
    initial = {e: (e[0]+e[1]+e[2]+e[0]*e[1]) % 2 for f in sets.values() for e in f}

    def cost(values, f):
        i, j = f
        x = [values[e] for e in sets[f]]
        return (1+i+j)*(x[0]+x[1]-x[2]-x[3])**2+(i+j+sum(x)) % 3

    colors, active = [], []
    for f in sorted(sets):
        mask = set(sets[f])
        touched = {g for g in sets if mask.intersection(sets[g])}
        for color, used in zip(colors, active):
            if used.isdisjoint(touched):
                break
        else:
            color, used = [], set()
            colors.append(color)
            active.append(used)
        color.append((f, touched))
        used.update(touched)
    total = 0
    for color, used in zip(colors, active):
        output = dict(initial)
        decrease = 0
        check('disjoint', len(used) == sum(len(m) for f, m in color))
        for f, touched in color:
            mask = sets[f]
            old = sum(cost(initial, g) for g in touched)
            trials = []
            for bits in product((0, 1), repeat=4):
                changed = dict(zip(mask, bits))
                candidate = initial | changed
                trials.append((sum(cost(candidate, g) for g in touched), bits))
            new, bits = min(trials)
            check('minimum', new <= old)
            decrease += old-new
            output.update(zip(mask, bits))
        total += decrease
        check('simultaneous', decrease == sum(cost(initial, g)-cost(output, g)
                                              for g in sets))
    check('strict', total > 0 and len(colors) > 1)


def layers():
    for values in ((0, 0, 0), (1, 1, 4), (3, 8, 15, 17), (124, 16, 17, 19)):
        for u in range(1, max(values)+3):
            count = lambda j: sum(x > j for x in values)
            check('square integral', sum(min(u, x)**2 for x in values)
                  == sum((2*j+1)*count(j) for j in range(u)))
            k = count(u)
            if k:
                check('sum at threshold', sum(x for x in values if x > u) > k*u)
    # Upper tail integral of 2u exp(-u/h) above H*h, after extracting exp(-H).
    for h, H in product((1, 7, 30), (1, 4, 10)):
        check('scaled integral', 2*h*(h*H+h) == 2*h*h*(H+1))


if __name__ == '__main__':
    mass_balance()
    incident_sets()
    layers()
    print("PASS", sum(checks.values()), dict(checks))
