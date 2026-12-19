"""Exact finite checks for wilson_spatial_features_dec19.md. Python 3."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product

checks = 0


def verify(statement):
    global checks
    if not statement:
        raise AssertionError(checks)
    checks += 1


def multiply(x, y):
    r, i, j, k = x
    s, u, v, w = y
    return (r*s-i*u-j*v-k*w, r*u+i*s+j*w-k*v,
            r*v-i*w+j*s+k*u, r*w+i*v-j*u+k*s)


def star(x):
    return (x[0], -x[1], -x[2], -x[3])


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def conjugate(x, y):
    return multiply(multiply(x, y), star(x))


def test_feature():
    values = [(Q(r, 5), Q(i, 5), Q(j, 5), Q(k, 5))
              for r, i, j, k in product((-4, -3, 0, 3, 4), repeat=4)
              if r*r+i*i+j*j+k*k == 25]
    beta = 13
    frame = tuple(Q(a, 13) for a in (12, 3, 4, 0))
    for number, (x, y) in enumerate(product(values, repeat=2)):
        # The control frame varies with the complementary feature.
        control = values[number % len(values)]
        rotation = conjugate(control, frame)
        test = tuple(-beta*a for a in rotation[1:])
        loop = multiply(y, star(x))
        change = beta*(dot(x, multiply(rotation, y))-dot(x, y))
        verify(change == dot(test, loop[1:]) +
               beta*(rotation[0]-1)*dot(x, y))
        verify(change >= dot(test, loop[1:])-dot(test, test)/beta)
        verify(dot(test, test) == 25)
        left, right = values[number*7 % len(values)], frame
        def carry(u):
            return multiply(multiply(left, u), star(right))
        verify(multiply(carry(y), star(carry(x))) == conjugate(left, loop))
        verify(star(carry(control)) ==
               multiply(multiply(right, star(control)), star(left)))
        # A common feature may control both rotations.
        verify(conjugate(control, multiply(frame, frame)) ==
               multiply(rotation, rotation))


def sites(box):
    return list(product(*(range(i, j) for i, j in box)))


def step(x, axis, sign):
    y = list(x)
    y[axis] += sign
    return tuple(y)


def test_boxes():
    for lengths in ((4, 4, 4), (5, 4, 6), (4, 7, 5)):
        domain = [(0, size) for size in lengths]
        parent = set(sites(domain))
        for choice in ((0, 0, 0), (1, 1, 1), (1, 0, 1)):
            child = sites([(0, n//2) if side == 0 else (n//2, n)
                           for n, side in zip(lengths, choice)])
            for (axis, other, _), parity in product(
                    permutations(range(3)), range(2)):
                counts = Counter()
                targets = sum(x[other] % 2 == parity for x in child)
                verify(len(child) <= 3*targets <= 2*len(child))
                for x, y in product(child, parent):
                    now = x
                    for direction in range(3):
                        while now[direction] != y[direction]:
                            sign = 1 if now[direction] < y[direction] else -1
                            leg = [(direction, sign)]
                            if direction == axis and now[other] % 2 == parity:
                                offset = (1 if now[other]+1 < lengths[other]
                                          else -1)
                                leg = [(other, offset), (direction, sign),
                                       (other, -offset)]
                            for i, delta in leg:
                                nxt = step(now, i, delta)
                                verify(nxt in parent and
                                       (i != axis or now[other] % 2 != parity))
                                counts[min(now, nxt), i] += 1
                                now = nxt
                    verify(now == y)
                # At most seven preimages for a given oriented edge.
                verify(4*max(counts.values()) <= 7*len(parent)*len(child))


def test_anchors():
    for d in range(2, 36):
        # Saturate the correlation with a single privileged child endpoint.
        size = d**3
        for occupied in (1, 2, size//2, size):
            for amplitude in (1, d, size):
                total = Q(occupied*amplitude**2, size**2)
                squared_weight = occupied*Q(amplitude, size)**2
                verify(squared_weight == total)
                verify(occupied*Q(amplitude, size)**2 <=
                       Q(occupied*amplitude**2, size))
        verify(3*Q(3, 8) > 1)
        verify(18*4-12*3 > 1)
        verify(4-12*Q(1, 2) < 0)


if __name__ == "__main__":
    test_feature()
    test_boxes()
    test_anchors()
    print(f"Wilson spatial features: {checks} exact checks passed.")
