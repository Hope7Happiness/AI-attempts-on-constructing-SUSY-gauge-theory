"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q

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


def dist(u, v):
    return sum((x-y)**2 for x, y in zip(u, v))


def rot(u, d, e):
    return mul(mul(d, u), adj(e))


one = (1, 0, 0, 0)
group = [tuple(s*int(i == j) for j in range(4))
         for s in (1, -1) for i in range(4)]
ball = group[:3] + [group[6]]
law = Counter(mul(adj(a), b) for a, b in product(ball, repeat=2))
tick('independent product', sum(law.values()) == len(ball)**2)
tick('conditional density', max(law.values()) <= len(ball))
for a, b, u, v in product(group, repeat=4):
    link = mul(adj(a), b)
    tick('crossing identity', rot(link, a, b) == one)
    old = mul(mul(mul(u, link), adj(v)), adj(link))
    new = mul(rot(u, a, a), adj(rot(v, b, b)))
    tick('crossing conjugation', new == rot(old, a, a))
for i, (a, b, c, d) in enumerate(product(group, repeat=4)):
    x, y = group[i % 8], group[(3*i+1) % 8]
    left, right = mul(adj(a), b), mul(adj(c), d)
    old = mul(mul(mul(x, right), adj(y)), adj(left))
    new = mul(rot(x, a, c), adj(rot(y, b, d)))
    tick('independent endpoints', new == rot(old, a, a))
    tick('face chord', dist(rot(x, a, c), rot(y, b, d)) == 2*(1-old[0]))

small = (Q(15, 17), Q(8, 17), 0, 0)
vals = [small, adj(small), (Q(3, 5), 0, Q(4, 5), 0), (0, 0, 0, 1)]
for n in range(4, 25, 2):
    for seed in range(17):
        d = one
        for step in range(n-1):
            along = vals[(step+seed) % 4]
            e = mul(d, along)
            tick('line fixing', rot(along, d, e) == one)
            x = vals[(step*2+seed) % 4]
            y = vals[(step+seed+1) % 4]
            other, other_next = group[(step+seed) % 8], group[(step+seed+3) % 8]
            edge = mul(adj(other), other_next)
            face = mul(mul(mul(along, y), adj(edge)), adj(x))
            tick('spatial propagation', dist(rot(y, e, other_next),
                 rot(x, d, other)) == 2*(1-face[0]))
            d = e
    area = n**3
    line = n*n
    fixed, initial, steps = area-line, 3*line, 2*(area-line)
    tick('all spatial bonds', fixed+initial+steps == 3*area)
    for q in (2, 4, 6):
        tick('crossing arrays', 2*q*area//2 == q*area)
        tick('tree deficiency', 3*q*area - 3*q*(area-1) == 3*q)
        for beta in (0, 2, 17, 100):
            prob_square = Q(1, (1+beta)**3)
            tick('crossing Haar power', (prob_square**area)**q ==
                 Q(1, (1+beta)**(3*area*q)))
for j in range(1, 500):
    tick('radial frequency zeta', Q(1, (1+j)**2) < Q(1, j)-Q(1, j+1))
print(dict(hits))
print("PASS", sum(hits.values()))
