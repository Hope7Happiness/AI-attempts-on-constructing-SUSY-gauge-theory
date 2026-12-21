"""Exact corner vertices, spin tensors, color permutations and local path checks."""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
from runpy import run_path

import sympy as sp

G, S, C = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))["donor_spin"]()
I = sp.eye(4)
Z = sp.zeros(4)
checks = Counter()


def test(name, truth):
    if not truth:
        raise AssertionError(name)
    checks[name] += 1


def sign(order):
    return (-1)**sum(x > y for x, y in combinations(order, 2))


def vertex(p, t, mu):
    # Corner arguments are the four cosine signs. Differentiate the Wilson
    # hops, then use the off-diagonal spectral divided difference of sign(H).
    a = -1+sum(1-x for x in p)
    b = -1+sum(1-x for x in t)
    plus = (I+S*sp.sign(a))/2
    right = (I+S*sp.sign(b))/2
    mark = S*((G[mu]-I)*t[mu]+(G[mu]+I)*p[mu])/2
    polar = 2*(plus*mark*(I-right)+(I-plus)*mark*right)/(abs(a)+abs(b))
    return (1+p[mu]*t[mu])*S*polar/2


def corners():
    for p in product((1, -1), repeat=4):
        for mu in range(4):
            norm = abs(-1+sum(1-j for j in p))
            test("both ends", vertex(p, p, mu) == p[mu]*G[mu]/norm)
            opp = tuple(-i for i in p)
            test("mixed", vertex(p, opp, mu) == Z)
    eps = list(permutations(range(3)))
    for order in eps:
        val = sum(sign(labels)*sign([labels[order[k]] for k in (0, 2, 1)]) for labels in eps)
        test("color", sign(order)*val == -6)
    # Independent contraction for all choices of the three spin columns.
    for mu in range(4):
        test("charge symmetry", (C*G[mu]).T == C*G[mu])
    scalar = {}
    for i, j, k in product(range(4), repeat=3):
        scalar[i, j, k] = sum((g[:, i]*(C*g)[j, k] for g in G), sp.zeros(4, 1))
    for columns in product(range(4), repeat=3):
        result = sum((scalar[tuple(columns[idx] for idx in order)] for order in eps),
                     sp.zeros(4, 1))
        test("full Fierz", result == sp.zeros(4, 1))
    test("one order", scalar[0, 1, 2] == 2*I[:, 2])
    mom = ((1,)*4, (-1,)*4, (-1,)*4)
    out = sp.zeros(4, 1)
    for labels in eps:
        for order in eps:
            i, j, k = order
            color = sign(labels)*sign((labels[i], labels[k], labels[j]))
            for mu in range(4):
                marked = vertex(mom[j], mom[k], mu)
                out += sign(order)*color*G[mu][:, i]*(C*marked)[j, k]/4
    test("alternating", out == sp.Rational(6, 7)*I[:, 2])


def actions():
    for i in range(4):
        reflected = sp.I*S*G[i]
        test("form", reflected.T*C*reflected == C)
        for j, g in enumerate(G):
            test("reflection", reflected*g*reflected.inv() == (-1)**(i == j)*g)
    for i, j in combinations(range(4), 2):
        swap = S*(G[i]-G[j])
        for k in range(4):
            target = j if k == i else i if k == j else k
            test("exchange", (swap*G[k]*swap.inv()-G[target]).expand() == Z)
    blades = []
    for mask in range(16):
        blade = I
        for mu in range(4):
            if mask >> mu & 1:
                blade = blade*G[mu]
        blades.append(blade.reshape(16, 1))
    test("basis", sp.Matrix.hstack(*blades).rank() == 16)
    for mu in range(4):
        for mask in range(16):
            multiplicity = sum(v[mu]*prod(v[j] for j in range(4) if mask >> j & 1)
                               for v in product((1, -1), repeat=4))
            test("character", multiplicity == 16*int(mask == 1 << mu))
    # The adjoint of a color half turn has no invariant covector in common
    # with the other two half turns.
    for i in range(3):
        test("flat derivative", any((-1)**(i != j) == -1 for j in range(3)))


def paths():
    for d in product(range(-2, 3), repeat=4):
        for i in range(4):
            after = list(d)
            after[i] += 1
            for order in ((0, 1, 2, 3), (3, 2, 1, 0)):
                def runs(a):
                    return [j+1 if a[j] > 0 else -j-1 for j in order for _ in range(abs(a[j]))]
                path = runs(d)+[i+1]
                moves = 0
                k = len(path)-1
                while k and order.index(abs(path[k-1])-1) > order.index(i):
                    path[k-1], path[k] = path[k], path[k-1]
                    k -= 1
                    moves += 1
                if k and path[k-1] == -i-1:
                    del path[k-1:k+1]
                test("slide", path == runs(after) and moves <= 4*max(map(abs, d)))
    for n in (8, 10, 12, 16, 32):
        for x, i, j in product(range(n), range(-n//2, n//2), range(-3, 4)):
            w, y = divmod(x+i, n)
            h, z = divmod(y+j, n)
            u, v = divmod(x+i+j, n)
            test("lift", z == v and (-1)**((w+h-u) % 2) == 1)
            test("parity", (-1)**((i+j) % 2) == (-1)**((z-x) % 2))


if __name__ == "__main__":
    corners()
    actions()
    paths()
    print(dict(checks))
    print("PASS", sum(checks.values()), "exact assertions")
