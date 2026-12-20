"""Issue #305. Finite paired-line and layer tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from itertools import combinations
from math import prod
from sympy import I, Matrix, Rational as R, diag, eye, expand, symbols, zeros

hits = Counter()


def tick(key, value):
    if not value:
        raise AssertionError(key)
    hits[key] += 1


def pf(mat):
    if mat.rows == 0:
        return 1
    result = 0
    for i in range(1, mat.rows):
        if mat[0, i]:
            rem = [j for j in range(1, mat.rows) if j != i]
            result += (-1)**(i-1)*mat[0, i]*pf(mat.extract(rem, rem))
    return expand(result)


def paired(values):
    return diag(*(v*eye(2) for v in values))


def turn(a, b, q):
    u = eye(8)
    u[2*a:2*a+2, 2*a:2*a+2] = 3*eye(2)/5
    u[2*b:2*b+2, 2*b:2*b+2] = 3*eye(2)/5
    u[2*a:2*a+2, 2*b:2*b+2] = 4*q/5
    u[2*b:2*b+2, 2*a:2*a+2] = -4*q.H/5
    return u


lines = range(4)
sets = [frozenset(y) for k in range(5) for y in combinations(lines, k)]
j2 = Matrix([[0, 1], [-1, 0]])
spin = diag(j2, j2, j2, j2)
chir = paired([1, 1, -1, -1])
charge = -spin*chir
one = eye(8)
flip = {s: paired([-1 if i in s else 1 for i in lines]) for s in sets}
frames = [one, turn(0, 2, j2)*turn(1, 3, eye(2))*turn(0, 1, diag(I, -I)),
          turn(0, 2, diag(I, -I))*turn(1, 2, j2)*turn(1, 3, eye(2))]
for u, eig in zip(frames, ([-1, -1, 4, 2], [3, 1, -1, -5], [4, 1, 2, 5])):
    tick("unitary", u.H*u == one)
    tick("paired frame", spin*u.conjugate() == u*spin)
    sharp = paired([1 if h > 0 else -1 for h in eig])
    changed = {s: (u*sharp*flip[s]*u.H).applyfunc(expand) for s in sets}
    base = (one+chir*changed[frozenset()])/2
    energies = {}
    for k in sets:
        total = 0
        for j in sets:
            g = flip[j]*chir
            m = ((one+g*changed[k])/2).applyfunc(expand)
            delta = -((one-flip[j])/2)*chir*changed[frozenset()]
            delta -= g*changed[frozenset()]*u*((one-flip[k])/2)*u.H
            tick("ordered changes", (m-base-delta).applyfunc(expand) == zeros(8))
            tick("rank", (m-base).rank() <= 2*(len(j)+len(k)))
            skew = -spin*g*m
            tick("paired skew", skew.T == -skew)
            value = abs(pf(skew))
            tick("square", expand(value**2-m.det(method="berkowitz")) == 0)
            tick("support", value == 0 or g.trace() == changed[k].trace())
            energies[j, k] = value
            total += value
        tick("observation probability", total == 1)
    if u == one:
        tick("zero vacuum", energies[frozenset(), frozenset()] == 0)
        tick("saturation", energies[frozenset(lines), frozenset()] == 1)
    for length in (2, 4, 8, 14):
        odds = [R(8-abs(h), 8+abs(h))**length for h in eig]
        cost = prod(1+w for w in odds)
        r = paired([(1-w)/(1+w) for w in odds])
        d = ((one+chir*u*sharp*r*u.H)/2).applyfunc(expand)
        tick("oriented sign", pf(charge*d) > 0)
        pole = prod(((8+h)**length+(8-h)**length)//2 for h in eig)
        tick("scalar", 2**4*pole == prod((8+abs(h))**length for h in eig)*cost)
        for j in sets:
            kj = flip[j]*chir
            mat = (one+kj*u*sharp*r*u.H)/2
            value = abs(pf((-spin*kj*mat).applyfunc(expand)))
            rhs = sum(energies[j, k]*prod(odds[i] for i in k) for k in sets)
            tick("positive layer expansion", rhs == cost*value)
            tick("original lower term", rhs >= energies[j, frozenset()])
            # Ordered expansion of the original centered insertions.
            read = 0
            for h in sets:
                if not h.issubset(j):
                    continue
                cols = [2*i+l for i in lines if i not in h for l in (0, 1)]
                adj = prod(charge[2*i, 2*i+1] for i in h)
                read += (-1)**(len(j)-len(h))*adj*pf((charge*d).extract(cols, cols))
            tick("centered signs", read == value)
x = symbols("x")
for length in range(2, 32, 2):
    polynomial = expand(((8+x)**length+(8-x)**length)/2)
    tick("monic", polynomial.coeff(x, length) == 1)
    tick("real even", polynomial.subs(x, -x) == polynomial)
    for h in range(-7, 8):
        tick("pair product", polynomial.subs(x, h) ==
             R((8+abs(h))**length, 2)*(1+R(8-abs(h), 8+abs(h))**length))
for power in range(1, 55):
    b = 3**power
    tick("noise", (1+R(1, b))*(1+R(2, b+1))/2 == (1+R(3, b))/2 <= 1)
print(dict(hits))
print("PASS", sum(hits.values()))
