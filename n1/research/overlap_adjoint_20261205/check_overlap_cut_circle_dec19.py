"""Exact arithmetic for the thermal circle of overlap boundary graphs.

Issue #305. Li Botao, operator. OpenAI Codex GPT-6 /root.
The finite wedge fixtures do not simulate the gauge integral.
"""
from collections import Counter, defaultdict
from itertools import combinations, product


hits = Counter()


def verify(label, test):
    if not test:
        raise AssertionError((label, hits[label]))
    hits[label] += 1


def parity():
    for s in range(1, 12):
        for d in range(2, 13, 2):
            for k in range(d+1):
                for x, y in [(None, None), *product(range(s), repeat=2)]:
                    sizes = []
                    nleft = k
                    for i in range(s):
                        nright = d-(i == x)-nleft
                        if min(nleft, nright) < 0:
                            break
                        sizes.extend((nleft, nright))
                        nleft = d-(i == y)-nright
                    if len(sizes) != 2*s:
                        continue
                    verify("joint degree", nleft == k)
                    order = [a for i in range(s) for a in
                             (2*((i+1) % s), 2*i+1)]
                    exponent = sum(sizes[order[i]]*sizes[order[j]]
                                   for i, j in combinations(range(2*s), 2)
                                   if order[i] > order[j])
                    seam = sum(sizes[1::2])+sizes[0]
                    if x is None:
                        verify("thermal sign", (exponent+seam) % 2 == 0)
                    if k >= 2 and min(sizes[::2]) >= 2:
                        shifted = [v+2*(2*(i % 2)-1) for i, v in enumerate(sizes)]
                        shift_exp = sum(shifted[order[i]]*shifted[order[j]]
                                        for i, j in combinations(range(2*s), 2)
                                        if order[i] > order[j])
                        verify("sector parity", (shift_exp-exponent) % 2 == 0)


def single(u):
    # The four target coordinates are (left copy 1, left copy 2,
    # right copy 1, right copy 2). Every wedge has common denominator 10.
    a, b, c, d = u
    verify("unitary", a*a+b*b == c*c+d*d == 25 and a*c+b*d == 0)
    columns = [(5, 0), (a, b), (0, 5), (c, d)]
    result = {}
    for i, j in combinations(range(4), 2):
        (w, x), (y, z) = columns[i], columns[j]
        value = w*z-x*y
        verify("exact dilation", value % 5 == 0)
        if value:
            result[(1 << i)+(1 << j)] = value//5
    verify("wedge norm", sum(v*v for v in result.values()) == 100)
    return result


fixtures = [single(x) for x in [(5, 0, 0, 5), (3, 4, -4, 3), (0, 5, 5, 0)]]


def wedge(indices):
    vector = {0: 1}
    for i, j in enumerate(indices):
        vector = {a+(b << (4*i)): u*v for a, u in vector.items()
                  for b, v in fixtures[j].items()}
    return vector


def permute(vector, s):
    # Pull B_i right to A_i right with minus and B_i left
    # to A_{i+1} left with a minus on the last slab only.
    result = {}
    for mask, value in vector.items():
        new_mask = 0
        for pos in range(4*s):
            if not mask >> pos & 1:
                continue
            i, slot = divmod(pos, 4)
            target = pos if slot >= 2 else 4*((i+1) % s)+slot
            if slot >= 2 or i == s-1:
                value = -value
            if (new_mask >> target).bit_count() % 2:
                value = -value
            new_mask |= 1 << target
        result[new_mask] = value
    verify("end permutation", len(result) == len(vector))
    return result


def remove(vector, x):
    return {m-(1 << x): v*(-1)**((m % (1 << x)).bit_count())
            for m, v in vector.items() if m >> x & 1}


def dot(x, y):
    return sum(v*y.get(m, 0) for m, v in x.items())


def multiply(x, y):
    z = defaultdict(int)
    for (i, j), a in x.items():
        for (j2, k), b in y.items():
            if j == j2:
                z[i, k] += a*b
    return z


def circle():
    k = defaultdict(int)
    for v in fixtures:
        for i, x in v.items():
            for j, y in v.items():
                k[(i % 4, j % 4), (i//4, j//4)] += x*y
    positive = multiply(k, {(j, i): a for (i, j), a in k.items()})
    power = positive
    for s in (1, 2, 3):
        plain = [wedge(u) for u in product(range(len(fixtures)), repeat=s)]
        signed = [permute(v, s) for v in plain]
        mean = sum(dot(x, y)**2 for x in plain for y in signed)
        verify("trace of power", mean == sum(a for (i, j), a in power.items()
                                              if i == j))
        rows = [[remove(v, i) for v in plain] for i in range(4*s)]
        cols = [[remove(v, i) for v in signed] for i in range(4*s)]
        for a, b in product(rows, cols):
            amount = sum(dot(x, y)**2 for x in a for y in b)
            verify("relative contraction", amount <= 2*mean)
        # Antisymmetry of repeated contractions includes different ends.
        for v in signed:
            for i, j in combinations(range(4*s), 2):
                verify("contraction order",
                       remove(remove(v, i), j) ==
                       {a: -x for a, x in remove(remove(v, j), i).items()})
        power = multiply(power, positive)


def powers():
    # Work in Z[a] with a^2+a=1, representing c+d*a by (c,d).
    def mul(x, y):
        c, d = x
        u, v = y
        return c*u+d*v, c*v+d*u-d*v

    a = (0, 1)
    p = (1, -1)
    verify("root", mul(a, a) == p)
    verify("slab limit", mul(a, (1, 1)) == (1, 0))
    verify("rank power", mul(p, (2, 1)) == (1, 0))
    verify("rank log", mul(p, (1, 1)) == a)
    verify("physical tail", mul((1, 1), (1, 1)) == (2, 1))
    for depth in range(1, 41):
        n = 32*3**depth
        for j in range(depth+1):
            for delta in [0, 1, 3**j-1]:
                choice = min(n//32, 3**j+delta)
                l = 1
                while 3*l <= choice:
                    l *= 3
                verify("ternary choice", l <= choice < 3*l and n % (2*l) == 0)
                verify("exceptional slices", (n//l)*l**2*n <= n**3)
    for d in range(1, 9):
        for sequence in combinations(range(1, 15), d):
            for r in range(d):
                for h in range(1, d-r+1):
                    # sigma_i = 2^(-sequence[-1-i]); squared products.
                    tail = d-r
                    t = sequence[tail-h]
                    verify("rank deletion", sum(sequence[:tail]) >=
                           t*h+sum(sequence[:tail-h]))


if __name__ == "__main__":
    parity()
    circle()
    powers()
    for label, count in sorted(hits.items()):
        print(label, count)
    print(sum(hits.values()), "exact checks passed")
