"""Exact tests of decorated bonds and cell counts in wilson_spatial_cuts_dec19."""
from fractions import Fraction as Q
from itertools import product

checks = 0


def test(truth):
    global checks
    if not truth:
        raise AssertionError(checks)
    checks += 1


def labels():
    for p in (Q(1, 7), Q(1, 2), Q(13, 15)):
        weights = [p, 1-p]
        for length in range(1, 9):
            for word in product(range(2), repeat=length):
                joint = sum(weights[j]*all(label == j for label in word)
                            for j in range(2))
                collapsed = weights[word[0]] if len(set(word)) == 1 else 0
                test(joint == collapsed)
                if length > 1:
                    independent = Q(1)
                    for i in word:
                        independent *= weights[i]
                    test(joint != independent)
        # Two independent interiors after gluing, one draw on every bond.
        for a, b, c, d in product(range(2), repeat=4):
            glued = sum(weights[x]*weights[y]*(x == a == b)*(y == c == d)
                        for x, y in product(range(2), repeat=2))
            test(glued == weights[a]*weights[c]*(a == b)*(c == d))


def cuts():
    for length in range(31, 120):
        for width in range(1, 6):
            # Double coordinates put the first plane on an odd coordinate.
            coord = {j % (2*length) for j in range(-2*width, 2*width+1)}
            hits = sum(bool({2*k+1, (2*k+1+length) % (2*length)} & coord)
                       for k in range(length))
            test(hits <= 4*width+2)
            test(sum(j % 2 == 0 for j in (1, length+1)) == length % 2)
        for side in range(2, length//5+1):
            n = 2*(length//(2*side))
            test(n % 2 == 0 and length-2*side < n*side <= length)
            count, tail = divmod(length, side)
            ordinary = count-int(bool(tail))
            test(abs(ordinary-n) <= 1)
            weight = Q(ordinary, n)
            if tail:
                b = side+tail
                long_n = 2*(length//(2*b))
                test(length-2*b < b*long_n <= length)
                test(Q(1, long_n) <= Q(6*side, length))
                weight += Q(1, long_n)
            test(1 <= weight <= 1+Q(10*side, length))


def prices():
    for length in range(40, 240):
        for steps in range(1, length//16):
            previous = Q(2*(steps-1), length)
            budget = Q(2*steps, length)
            test(previous+Q(2, length) == budget)
            test(budget <= 1)
    for dimension in range(1, 512):
        test(Q(dimension**2*dimension**2, dimension**7) == Q(1, dimension**3))
    test(1+Q(1, 2) < 2)
    test(5*2 < 20 < 40)
    test(8-100 < 0 and 2-20 < 0)


if __name__ == "__main__":
    labels()
    cuts()
    prices()
    print(f"Wilson spatial cuts: {checks} exact checks passed.")
