"""Exact spin multiplication kernels, thermal weights and path checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from sympy import Matrix, Rational, zeros, eye, kronecker_product

counts = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    counts[key] += 1


def spin(k):
    z, up, down = (zeros(k+1) for _ in range(3))
    for j in range(k+1):
        z[j, j] = Rational(k-2*j, 2)
        if j:
            up[j-1, j] = j
        if j < k:
            down[j+1, j] = k-j
    return z, up, down


def casimir(n):
    return Rational(n*(n+2), 4)


def monomials(degrees):
    return list(product(*(range(i+1) for i in degrees)))


def multiplication(degrees, partner):
    # Substitute the spinor at "partner" by the spinor at site zero.
    inputs = monomials(degrees)
    degrees = list(degrees)
    degrees[0] += degrees.pop(partner)
    rows = {x: i for i, x in enumerate(monomials(degrees))}
    a = zeros(len(rows), len(inputs))
    for j, source in enumerate(inputs):
        target = list(source)
        target[0] += target.pop(partner)
        a[rows[tuple(target)], j] = 1
    return a


def determinant_product(degrees):
    # Multiply by the product of one bracket for each partner.
    outputs = {x: i for i, x in enumerate(monomials(degrees))}
    reduced = [degrees[0]-(len(degrees)-1)] + [t-1 for t in degrees[1:]]
    inputs = monomials(reduced)
    a = zeros(len(outputs), len(inputs))
    for j, source in enumerate(inputs):
        for choices in product((0, 1), repeat=len(degrees)-1):
            dest = (source[0]+sum(choices),) + tuple(
                i+1-c for i, c in zip(source[1:], choices))
            a[outputs[dest], j] += (-1)**sum(choices)
    return a


def channels():
    for p in (1, 2):
        for t in range(1, p+1):
            a, b, c = spin(p)
            d, e, f = spin(t)
            dot = (kronecker_product(a, d) +
                   (kronecker_product(b, f)+kronecker_product(c, e))/2)
            expected = {}
            for s in range(p-t, p+t+1, 2):
                val = (casimir(s)-casimir(p)-casimir(t))/2
                expected[val] = s+1
                if s < p+t:
                    check("lower spin sign", val <= -casimir(t)/2 < 0)
                else:
                    check("strictly above cap", s > p)
            check("coupled spectrum", dot.eigenvals() == expected)
            multiply = multiplication((p, t), 1)
            check("highest channel", multiply.rank() == p+t+1
                  and multiply*dot == Rational(p*t, 4)*multiply)
            projector = eye(dot.rows)
            for val in expected:
                if val < 0:
                    projector = projector*(dot-val*eye(dot.rows))/(Rational(p*t, 4)-val)
            check("projection kernel", projector**2 == projector and
                  projector.rank() == multiply.rank() and multiply*projector == multiply)
        for number in range(1, p+2):
            for ts in product(range(1, p+1), repeat=number):
                degrees = (p,)+ts
                a = Matrix.vstack(*(multiplication(degrees, j)
                                    for j in range(1, number+1)))
                b = determinant_product(degrees)
                check("annihilation", a*b == zeros(a.rows, b.cols))
                check("exact kernel", a.cols-a.rank() == b.rank()
                      == max(0, p-number+1)*prod(ts))
                if number > p:
                    check("no common support", a.rank() == a.cols)


def thermal():
    for n in range(3, 19):
        for u, v in product(range(7), repeat=2):
            a, b = F(u, 6), F(v, 6)
            weighted = (a*(n-1)+b)/n
            check("thermal powers", weighted**n >= a**(n-1)*b)
            for gamma in range(1, 5):
                h = F(1, gamma+2)
                ratio = 1-gamma*h
                value = (a-ratio*weighted)/h
                check("strict term", value >= gamma*a-1/(n*h))
                ratio = 1+h/F(n)
                value = (a-ratio*weighted)/h
                check("other terms", value >= -a/n-ratio/(n*h))


def graph():
    box = set(product(range(-2, 3), repeat=3))
    inner = set(product(range(-1, 2), repeat=3))
    boundary = box-inner
    adj = {v: {tuple(c+delta*(j == i) for i, c in enumerate(v))
               for j, delta in product(range(3), (-1, 1))} & box for v in box}
    for n in range(3):
        for deletions in combinations(sorted(inner), n):
            remaining = box.difference(deletions)
            start = min(inner-set(deletions))
            seen, todo = {start}, [start]
            while todo:
                for w in adj[todo.pop()] & remaining-seen:
                    todo.append(w)
                    seen.add(w)
            check("connected complement", seen == remaining)
            for v in inner-set(deletions):
                rays = [set(tuple(c+m*delta*(i == j) for i, c in enumerate(v))
                            for m in range(1, 4)) & box
                        for j, delta in product(range(3), (-1, 1))]
                check("clear boundary rays", sum(bool(ray & boundary) and
                      not ray.intersection(deletions) for ray in rays) >= 6-n)


if __name__ == "__main__":
    channels()
    thermal()
    graph()
    print(dict(counts))
    print("PASS", sum(counts.values()))
