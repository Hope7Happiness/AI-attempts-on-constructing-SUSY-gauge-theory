"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from itertools import product
from math import prod
from fractions import Fraction as Q
from sympy import Matrix, I, Rational as R, diag, eye, zeros, cancel

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def change(x, i, a):
    return x[:i]+(a,)+x[i+1:]


def mul(u, v):
    a, b, c, d = u
    w, x, y, z = v
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y+c*w+d*x-b*z, a*z+d*w+b*y-c*x)


def adj(u):
    return (u[0], -u[1], -u[2], -u[3])


one = (1, 0, 0, 0)
group = [tuple(s*int(i == j) for j in range(4))
         for s in (1, -1) for i in range(4)]


def bond(x, i):
    h = sum((2*j+i+1)*v for j, v in enumerate(x))
    return group[(3*i+h+1) % 8]


def step(x, i, sign):
    y = change(x, i, x[i]+sign)
    return y, bond(x, i) if sign == 1 else adj(bond(y, i))


def walk(root, x):
    z, g = root, one
    for i in range(4):
        while z[i] != x[i]:
            z, link = step(z, i, 1 if x[i] > z[i] else -1)
            g = mul(g, link)
    return g


def face(z, i, j):
    p, h = z, one
    for a, s in [(i, 1), (j, 1), (i, -1), (j, -1)]:
        p, u = step(p, a, s)
        h = mul(h, u)
    return h


def paths(lengths):
    sites = list(product(*(range(l) for l in lengths)))
    count = Counter()
    for root in sites:
        frame = {x: walk(root, x) for x in sites}
        for x in sites:
            for i in range(4):
                if x[i]+1 == lengths[i]:
                    continue
                y, link = step(x, i, 1)
                value = mul(mul(frame[x], link), adj(frame[y]))
                faces = []
                for j in range(i+1, 4):
                    for h in range(min(x[j], root[j]), max(x[j], root[j])):
                        z = x[:j]+(h,)+root[j+1:]
                        count[(i, j, z)] += 1
                        faces.append(face(z, i, j))
                tick('root path', 1-value[0] <= len(faces)*sum(1-f[0] for f in faces))
    tick('multiplicity', max(count.values()) <= max(lengths)*len(sites))
    for (i, j, z), copies in count.items():
        tick('exact multiplicity', copies*lengths[j] ==
             len(sites)*2*(z[j]+1)*(lengths[j]-1-z[j]))


def equal(x, y):
    return (x-y).applyfunc(cancel) == zeros(x.rows, x.cols)


for lengths in [(2, 3, 2, 2), (3, 2, 3, 2), (4, 2, 1, 3)]:
    paths(lengths)
for v in range(2, 14):
    a = R(v, v+1)
    s = diag(1, a, a*a, a**3)
    t = Matrix([[1, 0], [R(1, v), 0], [0, -R(1, v)], [0, 1]])/2
    b = diag(1, 2, 3, 4)+I*t*t.adjoint()
    b[1, 2] = I
    b[2, 1] = -I
    u = s*b*s.inv()
    tick('conjugated inverse', equal(t.adjoint()*s.inv()*u.inv()*s*t,
                                     t.adjoint()*b.inv()*t))
    tick('conjugation order', not equal(t.adjoint()*s*u.inv()*s.inv()*t,
                                         t.adjoint()*b.inv()*t))
    f = t*diag(1, -1)
    bp = diag(1, -1, v, -v)+I*f*f.adjoint()
    lhs = t.adjoint()*b.inv()*t-f.adjoint()*bp.inv()*f
    rhs = ((t-f).adjoint()*b.inv()*t+
           f.adjoint()*bp.inv()*(bp-b)*b.inv()*t+
           f.adjoint()*bp.inv()*(t-f))
    tick('response subtraction', equal(lhs, rhs))
for j in range(2, 104):
    a = Q(1, j)
    d, s, beta = j**2, j**5, j**15
    tick('root cost', Q(s*s, beta)+Q(1, s) == 2*a**5)
    tick('low momentum rank', d*a**3 == a)
    tick('difference rank', d*a**5/(a*a) == a)
    tick('transmission exponent', a*(d-1) >= Q(j, 2))
    tick('short interval', d <= s <= beta)
print(dict(hits))
print("PASS", sum(hits.values()))
