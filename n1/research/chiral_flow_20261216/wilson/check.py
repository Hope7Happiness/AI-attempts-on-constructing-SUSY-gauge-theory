"""Finite checks for the Wilson mass bound. Run with python3 -I -B."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

checks = Counter()


def check(key, statement):
    if not statement:
        raise AssertionError(key)
    checks[key] += 1


def shift(x, i, d=1, period=None):
    value = x[i]+d
    if period:
        value %= period
    return x[:i]+(value,)+x[i+1:]


def path_sum(link, root, x):
    z = root
    total = 0
    for i, target in enumerate(x):
        while z[i] < target:
            total += link[z, i]
            z = shift(z, i)
        while z[i] > target:
            z = shift(z, i, -1)
            total -= link[z, i]
    return total


def tree_checks():
    # The oriented linear curl reconstructs a tree-gauged link including
    # reversed root runs. Verify per-root and averaged face multiplicities.
    for L in (2, 3, 4):
        sites = list(product(range(L), repeat=4))
        links = {(x, i): (37*k + 5*i + k*k*(1+i)) % 97 - 48
                 for k, x in enumerate(sites) for i in range(4) if x[i]+1 < L}
        cumul = Counter()
        for root in sites:
            potentials = {x: path_sum(links, root, x) for x in sites}
            current = Counter()
            for (x, i), value in links.items():
                actual = value+potentials[x]-potentials[shift(x, i)]
                faces = set()
                expansion = 0
                for j in range(i+1, 4):
                    for level in range(min(root[j], x[j]), max(root[j], x[j])):
                        y = x[:j]+(level,)+root[j+1:]
                        faces.add((y, i, j))
                        curl = (links[y, i]+links[shift(y, i), j]
                                -links[shift(y, j), i]-links[y, j])
                        expansion += (1 if x[j] < root[j] else -1)*curl
                check("tree curl", expansion == actual and len(faces) <= 3*L)
                current.update(faces)
            for (_, _, j), k in current.items():
                check("fixed root", k <= L**(4-j))
            cumul.update(current)
        check("root average", len(cumul) == 6*(L-1)**2*L**2
              and max(cumul.values()) <= L*len(sites))


def shell_checks():
    # Character arithmetic in F_29 at a primitive seventh root. On each
    # forbidden plane test that the tree-gauged array lies in the tensor
    # product of the three tangential spans {1,x,z^x,z^(-x),delta_(x=6)}.
    L, p, z = 7, 29, 16
    check("root of unity", z != 1 and pow(z, L, p) == 1)
    sites = list(product(range(L), repeat=4))
    axes = range(4)
    for root in ((0, 0, 0, 0), (4, 2, 6, 3)):
        links = {}
        for x in sites:
            for i in axes:
                # Each factor has support in {-1,0,1} mode numbers.
                links[x, i] = prod((j+i+1)*pow(z, a, p) + 2
                                   + (2*i+j+1)*pow(z, -a, p)
                                   for j, a in enumerate(x)) % p
        potential = {x: path_sum(links, root, x) for x in sites}
        gauged = {(x, i): (v+potential[x]-potential[shift(x, i, period=L)]) % p
                  for (x, i), v in links.items()}
        for x in sites:
            if x == root:
                continue
            i = max(i for i in axes if x[i] != root[i])
            y = x if x[i] < root[i] else shift(x, i, -1)
            check("tree zero", gauged[y, i] == 0)
        for i, normal, tangent in product(axes, repeat=3):
            if normal == tangent:
                continue
            planes = {L-1} if normal == i else {0, L-1}
            for x in sites:
                if x[normal] not in planes or x[tangent] != 0:
                    continue
                row = [gauged[shift(x, tangent, k), i] for k in range(L)]
                # Noncyclic differences allow a linear term at frequency zero.
                if tangent == i:
                    row.pop()  # Wrap endpoint may contribute an extra delta.
                for factor in (1, 1, z, pow(z, -1, p)):
                    row = [(b-factor*a) % p for a, b in zip(row, row[1:])]
                check("boundary rank", not any(row))
    for L in range(2, 300):
        shells = [2**j for j in range(L.bit_length()) if 2**j <= L//2]
        check("shell trace", sum(j**3*F(L, j)**2 for j in shells) <= L**3)
        check("shell variance", sum(j**4*F(L, j)**4 for j in shells)
              == L**4*len(shells))


def symbol_checks():
    # Rational sin^2(q/2), including several doubler directions.
    for x in product((F(0), F(1, 11), F(1, 4), F(2, 3), F(1)), repeat=4):
        X = sum(x)
        if X == 0:
            continue
        kinetic = 2*X
        denom = kinetic**2+sum(4*t*(1-t) for t in x)
        tr = sum((1-t)*(1-t/X) for t in x)
        check("symbol", kinetic/denom <= F(1, 2))
        check("one loop", 3/(4*X)+2*kinetic*tr/(4*X*denom)
              == 2/(4*X)+4/denom)
        for rho in (1, 4, 1024):
            check("penalty", 0 <= 1-rho*denom/(kinetic+rho*denom)
                  <= F(1, 2*rho))
    for j in range(-64, 65):
        h = F(j, 256)
        # Twice the log of the second moment is bounded by 2 h^2.
        check("Gaussian tilt", 0 < (1+h)**2/(1+2*h) <= 1+2*h*h)


def scale_checks():
    # Powers of L, where epsilon is of order L^(-1).
    g, delta, R = F(-21, 2), F(-5, 2), 10
    check("relative Hessian", F(5, 2)+delta == 0)
    check("Taylor", g+F(17, 2) < 0)
    check("weight", g+10 < 0)
    check("output", max(F(7, 2)+delta, g+F(13, 2))-2 <= -1)
    check("coverage", 1-R < -1 and 2*(R+g) == -1)
    check("rough cost", -5+2*delta-2*g == 11 == -R-2*g > 4)
    check("coercivity", 2+4*g-(2*g-1) == -18)
    check("defect", 2*g+2 < -5 and -5+4*R > -2*g)
    check("remainder", F(2, 21) > F(1, 11) > F(1, 100))


if __name__ == "__main__":
    tree_checks()
    shell_checks()
    symbol_checks()
    scale_checks()
    print(dict(sorted(checks.items())))
    print(f"PASS {sum(checks.values())} finite checks")

