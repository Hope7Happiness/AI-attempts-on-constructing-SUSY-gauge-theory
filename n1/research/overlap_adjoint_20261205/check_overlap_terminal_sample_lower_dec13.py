"""Exact auxiliary query checks for Issue #305. No physical sampling.
OpenAI Codex GPT-6 /root/aux_review, under Li Botao.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError("sample obstruction check failed")
    count += 1


def normalize(masses):
    total = sum(masses)
    return tuple(value / total for value in masses)


def mix(left, right, theta):
    return tuple(theta * x + (1-theta) * y for x, y in zip(left, right))


def test_family(rank, d):
    # The common bulk factor cancels. Component vectors list the base
    # followed by the excited multiplicities with A=0,...,rank.
    delta, x = F(1, 7), F(1, 5)
    w0 = 1 / (1 + F(2**(d+rank-1), 1) / delta / x**rank)
    components = []
    for parity in (0, 1):
        weights = [F(0)] * (rank+1)
        weights[0] += 1-delta
        for bits in product((0, 1), repeat=rank):
            if sum(bits) % 2 == parity:
                weights[sum(bits)] += delta * F(2, 2**rank)
        check(sum(weights) == 1)
        components.append((w0,) + tuple((1-w0)*p for p in weights))
    for k in range(rank):
        check(sum((a-b)*comb(i, k) for i, (a, b)
                  in enumerate(zip(components[0][1:], components[1][1:]))) == 0)
    for i in range(1, d//2+1):
        theta = F(2**(2*i), 2**d)
        prior = mix(*components, theta)
        check(prior[0] == w0)
        check(1 + prior[-1]*x**rank/w0 == 1 + 4**i)
        for s, t in product((F(1, 64), F(1, 2), F(1), F(2)), repeat=2):
            tilt = (F(1),) + tuple(x**rank*s**j*t**(rank-j)
                                    for j in range(rank+1))
            def tilted(a):
                return tuple(p*r for p, r in zip(a, tilt))
            first, second = map(tilted, components)
            new_prior = tilted(prior)
            bit = theta * sum(first) / sum(new_prior)
            check(mix(normalize(first), normalize(second), bit)
                  == normalize(new_prior))
            if s == t:
                check(bit == theta)
                check(sum(new_prior)/w0 == 1 + 2**(d+rank-1)*t**rank/delta)
            if theta < 1:
                check(bit/(1-bit) == theta/(1-theta)*sum(first)/sum(second))


def test_transcripts():
    # An adaptive channel. Its odds multiplier depends on the entire
    # previous bit string and depth. Distinct outputs have disjoint
    # accuracy intervals by the ratio test below.
    for d in (10, 30, 80):
        targets = [1 + 4**i for i in range(1, d//2+1)]
        check(all(F(b, a) >= F(17, 5) for a, b in zip(targets, targets[1:])))
        for depth in range(5):
            aggregate = 0
            for i in range(1, d//2+1):
                theta = F(4**i, 2**d)
                nodes = [F(1)]
                for level in range(depth):
                    children = []
                    for index, mass in enumerate(nodes):
                        ratio = F(3**(index+1), 2**(level+1))
                        p = theta*ratio / (1-theta + theta*ratio)
                        children.extend([mass*(1-p), mass*p])
                    nodes = children
                check(sum(nodes) == 1)
                aggregate += sum(v for j, v in enumerate(nodes)
                                 if (7*j+1) % len(targets) == i-1)
            check(aggregate <= 2**depth)
    # Bernoulli log partition curvature and target derivative bounds.
    # The relevant odds z satisfy exp(z) in [1/27,1] since e < 3.
    for i in range(1, 28):
        odds = F(i, 27)
        theta = odds/(1+odds)
        check(theta*(1-theta) <= F(1, 4))
        check((1-theta)*64*theta/(1+64*theta) > F(1, 3))


if __name__ == "__main__":
    for rank in (2, 4, 6, 8):
        test_family(rank, 12)
    test_transcripts()
    print(f"{count} exact auxiliary sampling checks passed")
