"""Exact tests of simultaneous parity changes and the summed spin comparison."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as F
from math import prod
from sympy import Matrix, I, eye, zeros, kronecker_product as kron, Rational as Q

count = Counter()


def check(key, passed):
    if not passed:
        raise AssertionError(key)
    count[key] += 1


def parity():
    for n in range(1, 9):
        domain = set(range(n))
        for bits in product((0, 1), repeat=n):
            a = {i for i in domain if bits[i]}
            for i, j in combinations(domain, 2):
                toggled = a ^ {i, j}
                check("involutive", toggled ^ {i, j} == a)
                check("total parity", len(toggled) % 2 == len(a) % 2)
            if len(a) % 2:
                continue
            for size in range(1, len(a)+1):
                for take in combinations(a, size):
                    x = set(take)
                    short = a-x
                    if size % 2:
                        for z in domain:
                            change = short ^ {z}
                            check("odd remainder", len(change) % 2 == 0)
                            check("one comparison", change ^ (short | {take[0]})
                                  == ({take[0]} ^ {z}))
                    else:
                        check("even remainder", len(short) % 2 == 0)


def casimir(k):
    return Q(k*(k+2), 4)


def copies(n):
    # The projector for k retains the full multiplicity space.
    axes = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), Matrix.diag(1, -1))
    d = 2**n
    js = [[kron(*(s/2 if i == x else eye(2) for i in range(n)))
           for s in axes] for x in range(n)]
    total = [sum((x[i] for x in js), zeros(d)) for i in range(3)]
    h = sum((a*a for a in total), zeros(d))
    sectors = list(range(n % 2, n+1, 2))
    ps = []
    for k in sectors:
        p = eye(d)
        for r in sectors:
            if r != k:
                p = p*(h - eye(d)*casimir(r))/(casimir(k)-casimir(r))
        check("projector", p.H == p and p*p == p and h*p == casimir(k)*p)
        check("multiplicity", p.trace() > 0 and p.trace() % (k+1) == 0)
        ps.append(p)
        for b in total:
            check("preserves spin", b*p == p*b)
    check("resolution", sum(ps, zeros(d)) == eye(d))
    for i in range(3):
        for x in range(n):
            b = js[x][i]
            c = sum(((p*b+b*p)/2 for p in ps), zeros(d))
            check("ordered input current", c == b)
        check("output current", sum((p*total[i]*p for p in ps), zeros(d))
              == total[i])
    if n > 1:
        check("not termwise", any(p*js[0][0] != js[0][0]*p for p in ps))


def placements():
    mu = (F(1, 6), F(1, 3), F(1, 2))
    g = [[F(1, 1+abs(x-y)) for y in range(3)] for x in range(3)]
    avg = [sum(w*a for w, a in zip(mu, row)) for row in g]
    mean = sum(w*a for w, a in zip(mu, avg))
    for k in range(1, 11):
        slots = [2]*(k//2) + [1]*(k % 2)
        self_cost = sum(F(j*(j+2), 2) for j in slots)
        check("individual cost", self_cost <= 2*k)
        check("highest copy", self_cost + sum(a*b for a, b in combinations(slots, 2))
              == F(k*(k+2), 2))
        spread, same = F(), F()
        comp = [F()]*3
        for zs in product(range(3), repeat=len(slots)):
            prob = prod(mu[z] for z in zs)
            for z, j in zip(zs, slots):
                comp[z] += prob*F(j, k)
            for (z, i), (y, j) in combinations(zip(zs, slots), 2):
                spread += prob*i*j*g[z][y]
                if z == y:
                    same += prob*i*j
        check("compression", tuple(comp) == mu)
        check("coincident draws", len(slots) == 1 or same > 0)
        check("cross energy", spread == mean*sum(i*j for i, j in combinations(slots, 2)))
    for m in range(1, 11):
        for x, o in product(range(3), repeat=2):
            row = [F((m+j)**2 - (m+x)**2, m+1) for j in range(3)]
            direct = row[o]-sum(w*(row[o]-row[z]) for z, w in enumerate(mu))
            check("path sign", direct == sum(w*b for w, b in zip(mu, row)))
    for x, y in product(range(3), repeat=2):
        e = g[x][x]+g[y][y]-2*g[x][y]
        check("pair reversal", e >= 0 and (e == 0) == (x == y))


if __name__ == "__main__":
    parity()
    placements()
    for n in (1, 2, 3, 4, 5):
        copies(n)
    print(dict(count))
    print("PASS", sum(count.values()))
