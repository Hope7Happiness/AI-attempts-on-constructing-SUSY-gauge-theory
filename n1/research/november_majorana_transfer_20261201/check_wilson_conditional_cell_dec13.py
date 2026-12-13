"""Exact cubical tests for the conditional Wilson residual."""
from fractions import Fraction as F
from itertools import product, combinations

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def rank_mod(rows, prime=1009):
    pivots = {}
    for r in rows:
        while r:
            i = min(r)
            if i not in pivots:
                z = pow(r[i], -1, prime)
                pivots[i] = {j: z*v % prime for j, v in r.items()}
                break
            c = r[i]
            for j, v in pivots[i].items():
                w = (r.get(j, 0)-c*v) % prime
                if w:
                    r[j] = w
                else:
                    r.pop(j, None)
    return len(pivots)


def cube(L):
    sites = list(product(range(L), repeat=4))
    axes = range(4)
    def step(x, i, d=1):
        return x[:i]+((x[i]+d) % L,)+x[i+1:]
    tree = set()
    for x in sites[1:]:
        i = max(i for i in axes if x[i])
        tree.add((step(x, i, -1), i))
    edges = {(x, i) for x in sites for i in axes if x[i] < L-1}
    free = sorted((x, i) for x, i in edges-tree
                  if all(0 < x[j] < L-1 for j in axes if j != i))
    pos = {e: i for i, e in enumerate(free)}
    check(len(tree) == L**4-1 and tree <= edges)
    check(len(edges) == 4*(L-1)*L**3)
    check(0 <= 3*(L**4-1)-len(free) <= 28*L**3)
    rows, observed, total, internal = [], set(), 0, 0
    for x in sites:
        for i, j in combinations(axes, 2):
            face = [(x, i), (step(x, i), j), (step(x, j), i), (x, j)]
            r = {pos[e]: s for e, s in zip(face, (1, 1, -1, -1)) if e in pos}
            val = sum((3*k-17)*s for k, s in r.items())
            total += val**2
            if x[i] == L-1 or x[j] == L-1:
                check(not r)
            else:
                internal += val**2
                observed.update(r)
                if r and L <= 5:
                    rows.append(r)
    check(total == internal)
    check(len(observed) == len(free))
    if L <= 5:
        # Full column rank over one prime proves full rank over the reals.
        check(rank_mod(rows) == len(free))
    lost = 12*(4*L**3 + L**4-(L-2)**4)
    check(lost <= 12**2*L**3)


def normalization():
    for a in product(range(-3, 4), repeat=3):
        t = sum(x*x for x in a)
        # Stereographic test curve has vector derivative a/2.
        for g in (F(1, 2), F(1, 17), F(1, 101)):
            u = g*g*t/16
            scalar = (1-u)/(1+u)
            vec = [g*x/(2*(1+u)) for x in a]
            check(scalar**2+sum(x*x for x in vec) == 1)
            action = 2*((1-scalar)**2 + sum(x*x for x in vec))
            check(action/g**2 == t/(2*(1+u)))


if __name__ == "__main__":
    for L in range(3, 8):
        cube(L)
    normalization()
    print("Wilson conditional cell:", count, "exact checks")
