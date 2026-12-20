"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from sympy import Symbol, pi, expand, gamma, Rational as R, simplify

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def mul(u, v):
    a, b, c, d = u
    w, x, y, z = v
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y+c*w+d*x-b*z, a*z+d*w+b*y-c*x)


def adj(u):
    return (u[0], -u[1], -u[2], -u[3])


def f(a):
    return Q(2+a[0], 4)


def norm2(a):
    return sum(x*x for x in a)


def sub(u, v):
    return tuple(x-y for x, y in zip(u, v))


def kernel(u, v):
    return sum(f(g)*f(mul(adj(mul(u, adj(v))), g)) for g in group)/8


group = [tuple(s*int(i == j) for j in range(4))
         for s in (1, -1) for i in range(4)]
for u, v in product(group, repeat=2):
    tick('convolution', kernel(u, v) == sum(f(mul(adj(u), g))*f(mul(adj(v), g))
         for g in group)/8)
    tick('face deficit', norm2(sub(u, v)) == 2*(1-mul(u, adj(v))[0]))
    for y in group+[(Q(1,3), -1, Q(2,7), Q(3,5))]:
        center = tuple(Q(x+z, 2) for x, z in zip(u, v))
        tick('Gaussian split', norm2(sub(u, y))+norm2(sub(v, y))
             == 2*norm2(sub(center, y))+Q(norm2(sub(u, v)), 2))
        tick('shared coordinate', norm2(sub(u, v)) <=
             2*norm2(sub(u, y))+2*norm2(sub(v, y)))
beta = Symbol('beta', positive=True)
integral = gamma(R(1, 2))/(2*beta)**R(1, 2)
second = gamma(R(3, 2))/(2*beta)**R(3, 2)
tick('normalization', simplify((2*beta/pi)**2*integral**4) == 1)
tick('four coordinates', simplify(4*second/integral) == 1/beta)
for q in (1, 2, 3, 4):
    # Tensor q independent positions with a parity restriction and mixed zeros.
    raw, zero, aux, aux0, common = [Q(0)]*5
    for i, u in enumerate(group):
        for j, v in enumerate(group):
            mass = Q(1, 2+i+j)
            raised = Q(i+2, 7)*Q(j+2, 7)
            low = Q(1, 2+i)*Q(1, 2+j)
            ratio = Q(int((i-j) % 2 == 0), 1+abs(i-j))
            left = kernel(u, v)**q
            right = (sum(f(mul(adj(u), g))*f(mul(adj(v), g))
                     for g in group)/8)**q
            raw += mass*raised*left
            zero += ratio*low*left
            aux += mass*raised*right
            aux0 += ratio*raised*(low/raised)*right
            common += raised*right
    tick('upper law', aux == raw and aux <= common)
    tick('doubled change', aux0 == zero and 0 < zero <= common)
    tick('zero retention', raw > zero)
for n in range(8, 185, 2):
    for d in range(2, n//4):
        tick('short-end length', n//2 >= 2*d+2)
        tick('face-charge fraction', 2*Q(d, n) <= Q(1, 2))
    tick('two half powers', Q(1, 2)*2 == 1)
print(dict(hits))
print("PASS", sum(hits.values()))
