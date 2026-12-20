"""Exact finite tests of overlap collar pieces, issue #305.

Li Botao, operator. OpenAI Codex GPT-6 /root. No gauge integral is simulated.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("check_overlap_collar_dec19.py")))
unit, adj, mul, word = (lib[x] for x in ("unit", "adj", "mul", "word"))
checks = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    checks[key] += 1


def free_pivots():
    # The free variable is at the root. Two children share no pivot.
    const = [unit(i, 1-i, i*i+2) for i in range(9)]
    x, y, z, a, b, c, d, e, f = const
    check("noncommuting", mul(x, y) != mul(y, x))
    for signs in product((1, -1), repeat=5):
        def signed(q, index):
            return q if signs[index] == 1 else adj(q)

        def evaluate(X, Y, Z):
            return (word(a, signed(X, 0), b, signed(Z, 1), signed(Y, 2)),
                    word(c, signed(X, 3), d), word(e, signed(Y, 4), f))

        original = evaluate(x, y, z)
        for targets in (original, (a, b, c), (b, c, a)):
            X = signed(word(adj(c), targets[1], adj(d)), 3)
            Y = signed(word(adj(e), targets[2], adj(f)), 4)
            Z = signed(word(adj(b), adj(signed(X, 0)), adj(a),
                            targets[0], adj(signed(Y, 2))), 1)
            check("pivots", evaluate(X, Y, Z) == targets)
            if targets == original:
                check("identity", (X, Y, Z) == (x, y, z))


def corners():
    # A face at the site is a pair of half-edges on different axes.
    pairs = [(i, j) for i, j in combinations(range(8), 2) if i//2 != j//2]
    check("corners", len(pairs) == 24)
    for omit in range(8):
        vertices = set(range(8))-{omit}
        for r in range(1, 7):
            for part in combinations(vertices, r):
                check("connected after deletion",
                      any(i != omit and j != omit and ((i in part) != (j in part))
                          for i, j in pairs))
    # A periodic cochain with every positive face equal to one flux unit.
    # 0 < alpha - theta <= 2 pi/N. Integer power arithmetic handles the wrap.
    for N in (32*3**4, 32*3**7):
        for x in product((0, 1, N-2, N-1), repeat=4):
            def power(y, i):
                return sum(y[:i])

            def step(i):
                return tuple((v+(i == k)) % N for k, v in enumerate(x))

            for i, j in combinations(range(4), 2):
                flux = power(x, i)+power(step(i), j)-power(step(j), i)-power(x, j)
                check("periodic", flux % N == 1)
    cap = Q(1)-Q(8, 480**2)+Q(8, 480**4)
    check("double angle", cap == 2*(1-Q(2, 480**2))**2-1)
    check("chain", Q(377*4, 480) > Q(355, 113))


def lists():
    # Face chains sharing double links with higher multiplicity transverse
    # links. Tested here as incidence lists, not as a proposed lattice field.
    for n in (377, 378, 756, 1012):
        use = {("e", i): {i, i+1} for i in range(n-1)}
        use.update({("j", i): {i, n+i, 2*n+i} for i in range(n)})
        for i in range(n):
            start = min(i, n-377)
            check("target in piece", start <= i < start+377)
            check("junction fixed", len(use["j", i]) == 3)
            check("double tree", all(use["e", j] == {j, j+1}
                  for j in range(start, start+376)))
    # Reproduce overlapping dependencies at several rounds. A piece with
    # free root uses its own pivot. Later stages may touch earlier faces.
    layer = {0: 1, 1: 1, 2: 2, 3: 2, 4: 3, 5: 3, 6: 4, 7: 4, 8: 4}
    touch = {0: {0}, 1: {1}, 2: {0, 1, 2}, 3: {1, 3},
             4: {2, 3, 4}, 5: {2, 3, 5}, 6: {4, 5, 6},
             7: {0, 5, 7}, 8: {3, 4, 8}}
    for count in range(1, 10):
        for targets in combinations(layer, count):
            need = set(targets)
            for j in (4, 3, 2, 1):
                for f in sorted(need):
                    if layer[f] == j:
                        need.update(touch[f])
            # Greedy assignment within each round using touched faces.
            done, support = set(), defaultdict(set)
            for j in range(1, 5):
                for f in sorted(need):
                    if layer[f] != j:
                        continue
                    check("earlier", touch[f]-{f} <= done)
                    i = 0
                    while touch[f] & support[j, i]:
                        i += 1
                    check("same stage", support[j, i].isdisjoint(touch[f]))
                    support[j, i].update(touch[f])
                    done.add(f)
            check("support", done == need == set.union(*support.values()))
            check("count", len(need) <= count*sum(3**i for i in range(4)))
            budget = Q(0)
            d = Q(1, 2)
            J = len(support)
            for step in sorted(support):
                eps = min(Q(1, 120*J), d/16)
                budget += eps
                # A sample gain sequence for checking the budget recursion.
                d1 = min(d/2, eps/1000)
                check("slack", d-4*eps >= d1 > 0)
                d = d1
            check("displacement", budget <= Q(1, 120) < Q(1, 58))


if __name__ == "__main__":
    free_pivots()
    corners()
    lists()
    print("PASS collar pieces", sum(checks.values()), dict(checks))
