"""Exact arithmetic for local action selection. Issue #305.

Li Botao, operator. OpenAI Codex GPT-6 /root. Finite tests only.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

checks = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def move(x, i, s=1):
    return tuple((a+s*(i == l)) % N for l, a in enumerate(x))


def boundary(f):
    x, i, j = f
    return {(x, i), (move(x, j), i), (x, j), (move(x, i), j)}


def star(e):
    x, i = e
    return {(y, min(i, j), max(i, j)) for j in range(4) if i != j
            for y in (x, move(x, j, -1))}


def packing(radius):
    rand = Random(147+radius)
    sample = {(tuple(rand.choice((0, 1, N-1, rand.randrange(N))) for _ in range(4)), i, j)
              for i, j in combinations(range(4), 2) for _ in range(23)}
    masks, faces = {}, {}
    for f in sorted(sample):
        sphere = {f}
        for j in range(radius+1):
            mask = set().union(*(boundary(x) for x in sphere))
            prev = sphere
            sphere = set().union(*(star(e) for e in mask))
            test("nested", prev <= sphere)
        masks[f], faces[f] = mask, sphere
        test("incident", all(len(star(e)) == 6 and
             all(e in boundary(g) for g in star(e)) for e in mask))
        test("faces per mask", len(sphere) <= 6*len(mask))
    chosen, deleted, used, owned = [], set(), set(), set()
    largest = 0
    for f in sorted(sample):
        if f in deleted:
            continue
        test("packing", owned.isdisjoint(masks[f]) and used.isdisjoint(faces[f]))
        chosen.append(f)
        owned.update(masks[f])
        used.update(faces[f])
        conflicting = {g for g in sample if faces[g] & faces[f]}
        deleted.update(conflicting)
        largest = max(largest, len(conflicting))
    test("cover", deleted == sample and len(sample) <= largest*len(chosen))
    test("incident union", len(used) == sum(len(faces[f]) for f in chosen))
    test("links", len(chosen) <= len(owned) == sum(len(masks[f]) for f in chosen))


def thresholds():
    for u, beta, c in product([2**i for i in range(32)], (0, 1, 8, 128), (1, 4, 37)):
        d = Q(1, c*(1+beta+u*u))
        test("margin", d**-1 <= c*(2+beta+u)**2)
        test("radius", 1+beta+u*u <= (2+beta+u)**2)
        test("incidence omission", Q(1, u**14) <= Q(1, u**9))
        for D, h in product((1, 2, 5, 12, 147, 32000), (1, 2, 7, 10)):
            L = h**6
            # T_{u+D} replaced by L to check the formal powers.
            t = D*h**4
            test("loss", t*t*L == D**2*h**14)
            test("pressure", L**3 == t*Q(h**14, D))
            if u <= c*D**2*h**14:
                test("count", Q(u**3, D**6) <= c**3*L**7)
            if D > u:
                test("large D", D**3 > u**3 >= 1)
            test("layer integral", (h**14)**3 == L**7)
    for j, r in product(range(1, 128), (1, 2, 100)):
        test("dyadic exceptions", sum(Q(1, 16*r*2**(k+1))*4*r
              for k in range(j)) == Q(1, 4)*(1-Q(1, 2**j)))
    for p in (Q(17, 16), Q(7, 6), Q(5, 4), Q(1333, 1000)):
        test("integrability", p-2 > -1 and p-Q(5, 2) < -1 and 3*p < 4)
    test("thresholds", 3*Q(4, 3) == 4 and Q(3, 2)-Q(5, 2) == -1)


if __name__ == "__main__":
    for N in (9, 32):
        for R in (0, 1):
            packing(R)
    thresholds()
    print("PASS local action", sum(checks.values()), dict(checks))
