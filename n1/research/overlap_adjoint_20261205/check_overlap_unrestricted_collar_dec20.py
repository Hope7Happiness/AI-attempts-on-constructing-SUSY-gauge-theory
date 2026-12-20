"""Coupling and margin counts, issue #305. Exact finite arithmetic.
Li Botao, operator. OpenAI Codex GPT-6 /root.
"""
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations
from math import comb

hits = Counter()


def check(label, good):
    if not good:
        raise AssertionError(label)
    hits[label] += 1


def selection():
    # Test the union and selection step with a rational identity margin
    # and a finite list of deficits. No assumption on independence.
    for V in (1, 2):
        for beta in (0, 1, 17, 1024):
            s = Q(1, 16)
            x = [Q(16*(j+2), 2) for j in range(6*V)]
            w = [beta*(s-1/a)+a for a in x]
            for m in range(1, 6*V+1):
                choices = list(combinations(range(6*V), m))
                check("choices", len(choices) == comb(6*V, m))
                check("union", sum(Q(1, 6*V*len(choices)) for _ in choices)
                      == Q(1, 6*V))
                maximum = max(sum(w[i] for i in group) for group in choices)
                check("maximal mask", maximum == sum(w[-m:]))
            for u in range(0, 130):
                ids = [j for j in range(len(x)) if x[j] > max(2/s, u)]
                check("joint charge", sum(w[i] for i in ids)
                      >= (s/2)*(1+beta+u)*len(ids))
            stops = [0]+x
            for p in (1, 2, 3, 5):
                total = sum((d**p-c**p)*sum(a > max(2/s, c) for a in x)
                            for c,d in zip(stops, stops[1:]))
                check("layers", total == sum(a**p for a in x if a > 2/s))


def inversion():
    # Replace the logarithm by a supplied integer upper bound h >= 1.
    # Check the seventh and sixth powers in the two alternatives of (5).
    for D in (1, 2, 3, 7, 19):
        for M in (1, 2, 6, 101):
            for V in ([1, M] if D == 1 and M <= 6 else [M*D**7]):
                for h in (1, 2, 7):
                    for y in (1, D, D+1, D**6*h*h, 3*D**6*h*h, 10**15):
                        for Y in (0, 1, M*y//2, M*y, M*y+1):
                            if M*y > Q(V*h*h, D)+Y:
                                continue
                            if M*y <= 2*Y:
                                check("integer cutoff", y <= 2*Y)
                            elif D > y:
                                check("larger length", M*y**7 <= V)
                            else:
                                check("joint exponent",
                                      M**6*y**7 <= (6*V)**6*(2*h*h)**7)
    for j in range(1, 90):
        for y in range(1, 100):
            z = Q(j*y, 4)
            check("excess", Q(1, 2)+z/y < j)
    for y in range(1, 100):
        check("geometric tail", sum(Q(1, 2**(k*y)) for k in range(1, 12))
              <= Q(2, 2**y))
        # Integer count, exponential survival 2^(-k*y) at the k-th count.
        prob = [Q(1, 2**(k*y))-Q(1, 2**((k+1)*y)) for k in range(12)]
        prob.append(Q(1, 2**(12*y)))
        for h in (Q(0), Q(1, 3), Q(5, 4), Q(13, 2)):
            excess = sum(max(k-h, 0)*v for k,v in enumerate(prob))
            check("positive part", excess <= Q(2, 2**y) and sum(prob) == 1)


def powers():
    check("previous endpoint", 18**2 > 5*7**2)
    check("log integral", Q(7, 3)+1 == Q(10, 3))
    check("inverse exponent", 6*Q(7, 6) == 7)
    for j in range(1, 101):
        p = 1+Q(j, 600)
        check("integral at zero", p-2 > -1)
        check("infinity", p-1-Q(7, 6) <= -1)
        check("level cost", 4+p-Q(7, 6)-3*p >= Q(1, 2))
        check("fixed rank", 2*p < 3*p)
    for V in (2, 6, 32**4, 96**4):
        for y in (1, V, V**6-1, V**6, V**6+1):
            check("absorption", (Q(1, y)**6 <= Q(V**6, y**7)) == (y <= V**6))


if __name__ == "__main__":
    selection()
    inversion()
    powers()
    print(dict(hits))
    print(sum(hits.values()), "exact checks")
