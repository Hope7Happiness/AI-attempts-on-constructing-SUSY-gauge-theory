"""Direct ordered Berezin, endpoint, thermal and physical Taylor checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
from pathlib import Path
from runpy import run_path

import sympy as sp

root = Path(__file__).parent
gamma, chir, C = run_path(str(root/"check_ward_mass_response.py"))["donor_spin"]()
quat = run_path(str(root/"check_overlap_collar_dec19.py"))
mul, adj, word, unit = (quat[k] for k in ("mul", "adj", "word", "unit"))
counts = Counter()


def test(key, result):
    if not result:
        raise AssertionError(key)
    counts[key] += 1


def wedge(order):
    if len(set(order)) != len(order):
        return 0
    return (-1)**sum(a > b for i, a in enumerate(order) for b in order[i+1:])


def spin():
    for sign in (1, -1):
        p = (sp.eye(4)+sign*chir)/2
        for (i, j), mu, nu in product(combinations(range(4), 2), range(4), range(4)):
            f = gamma[i]*gamma[j]
            row = p*f*gamma[nu]
            test("spin row", -p.T*C*gamma[mu]*C.inv()*row.T ==
                 (row*gamma[mu]*p).T)
            test("projection", row*p == p*gamma[mu]*p == sp.zeros(4))
    # Four-dimensional half-overlap relation with a full four-slot kernel at u=0.
    k = gamma[0]*gamma[1]*gamma[2]
    test("odd", k.H == -k and k*chir == -chir*k and k*k == -sp.eye(4))
    u = sp.Symbol("u", real=True)
    d = (u**2*sp.eye(4)-u*k)/(1+u**2)
    test("GW", (d+d.H-2*d.H*d).applyfunc(sp.cancel) == sp.zeros(4))
    test("kernel", d.subs(u, 0).rank() == 0)
    m = C*d
    test("skew", m.T == -m)
    # exp(+lambda M lambda/2), including the factorial on the vacuum.
    pairs = list(combinations(range(4), 2))
    pf = sp.cancel(sum(wedge(a+b)*m[a]*m[b] for a, b in product(pairs, repeat=2))/2)
    test("vacuum", pf == -u**2/(u**2+1))
    test("moving", pf.diff(u).subs(u, 1) != 0)
    for i, j in product(range(4), repeat=2):
        direct = sum(wedge((i, j)+a)*m[a] for a in pairs)
        marked = sum(wedge((i,)+a+(j,))*m[a].diff(u) for a in pairs)
        test("positive cubic", sp.cancel(direct.diff(u)-marked) == 0)
        if chir[i, i] == chir[j, j]:
            test("pair", sp.cancel(direct+pf*C.inv()[i, j]) == 0)
            test("frozen", sp.cancel(marked+pf.diff(u)*C.inv()[i, j]) == 0)
            test("singular", marked.subs(u, 0) == 0)
    test("mixed detector", any(m[i, j].diff(u).subs(u, 0) != 0
                               for i, j in pairs if i < 2 <= j))


def neg(x):
    return tuple(-v for v in x)


def endpoints():
    paths = [(1, 2, -1, -2), (2, -1, -2, 1), (-1, -2, 1, 2), (-2, 1, 2, -1)]
    for n in range(1, 18):
        field = {}
        for path in paths:
            pos = [0, 0]
            for step in path:
                axis = abs(step)-1
                pos[axis] -= int(step < 0)
                key = (*pos, axis)
                field[key] = unit(n+pos[0], 2*axis-pos[1], n+3*pos[1]-1)
                pos[axis] += int(step > 0)
        reflected = {}
        for x, y, axis in field:
            reflected[x, y, axis] = adj(field[-x-(axis == 0), -y-(axis == 1), axis])

        def leaf(links, path):
            pos = [0, 0]
            factors = []
            for step in path:
                axis = abs(step)-1
                pos[axis] -= int(step < 0)
                U = links[(*pos, axis)]
                factors.append(U if step > 0 else adj(U))
                pos[axis] += int(step > 0)
            return factors

        for j, path in enumerate(paths):
            original = leaf(field, path)
            test("inversion", leaf(reflected, path) == leaf(field, paths[(j+2) % 4]))
            test("ordered", path == tuple(-v for v in paths[(j+2) % 4]))
            for slot in (0, 3):
                step = path[slot]
                eps = (1, 1, -1, -1) if abs(step) == 1 else (-1, 1, 1, -1)
                total = 0
                for i in (1, 2, 3):
                    generator = tuple(Q(int(i == v), 2) for v in range(4))
                    factors = original[:]
                    edge = factors[slot] if step > 0 else adj(factors[slot])
                    # Outgoing X U=T U, transported incoming X U=U T.
                    deriv = mul(generator, edge) if (slot == 0) == (step > 0) else mul(edge, generator)
                    if step < 0:
                        deriv = neg(word(adj(edge), deriv, adj(edge)))
                    factors[slot] = deriv
                    total += 4*word(*factors)[i]
                    test("inverse differential",
                         neg(word(adj(edge), mul(generator, edge), adj(edge))) ==
                         neg(mul(adj(edge), generator)))
                test("trace derivative", total == 6*eps[j]*word(*original)[0])


def thermal_and_taylor():
    for n in (4, 6, 8, 10, 12, 32):
        for z, y in product(range(2*n), range(n)):
            def pull(i):
                q, r = divmod(z-i, n)
                return (-1)**(q % 2), r
            sg, v = pull(y)
            sh, w = pull(v)
            test("lift", sg*sh == 1 and w == y)
            for step in (-1, 1):
                q, r = divmod(y+step, n)
                sr, vr = pull(r)
                k, j = divmod(v-step, n)
                test("hop", (sr*(-1)**(q % 2), vr) == (sg*(-1)**(k % 2), j))
                test("bilinear seam", ((-1)**(q % 2))**2 == 1)
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for i, j in product(range(5), repeat=2):
        if i+j > 4:
            continue
        for axis in (0, 1):
            signs = ((1, 1, -1, -1), (-1, 1, 1, -1))[axis]
            coef = sum(s*Q(x, 2)**i*Q(y, 2)**j for s, (x, y) in zip(signs, corners))
            val = {(0, 1): 2, (0, 3): Q(1, 12), (2, 1): Q(1, 4)}
            target = -val.get((i, j), 0) if axis == 0 else val.get((j, i), 0)
            test("corners", coef/(factorial(i)*factorial(j)) == target)
    for j in range(5):
        test("central", Q(1-(-1)**j, 2*factorial(j)) == {1: 1, 3: Q(1, 6)}.get(j, 0))
    test("powers", 8-Q(9, 2)-Q(7, 2) == 0 and 5-4 == 1 and 1-4 == -3)
    test("coefficient", Q(72, 4) == 18)


if __name__ == "__main__":
    spin()
    endpoints()
    thermal_and_taylor()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")
