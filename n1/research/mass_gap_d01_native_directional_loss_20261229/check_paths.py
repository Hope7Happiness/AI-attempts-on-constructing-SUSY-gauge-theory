"""Compare two reductions with literal paths in a cyclic group algebra.

All coefficients are integers. No floating-point angle is used. The
finite angle models stress the counting identities independently of
the large-b admission estimates in spokes.md.
"""
from collections import Counter
from itertools import permutations, product
from math import comb, prod

AXES = range(4)
ORDERS = tuple(permutations(AXES))
M = 128
UNIT = Counter({0: 1})
checks = 0


def require(condition, detail):
    global checks
    if not condition:
        raise ValueError(detail)
    checks += 1


def convolution(left, right):
    out = Counter()
    for x, p in left.items():
        for y, q in right.items():
            out[(x+y) % M] += p*q
    return out


def multiply(values):
    out = UNIT
    for v in values:
        out = convolution(out, v)
    return out


def boxes(b):
    out = {}
    for t in range(-2*b+2, 2*b-1):
        m = t + 2*b - 2
        out[t] = sum((-1)**j * comb(4, j) * comb(m-j*b+3, 3)
                     for j in range(5) if m >= j*b)
    return out


def schedule(b):
    while b > 1:
        b, rem = divmod(b, 3)
        if rem:
            raise ValueError("non-ternary width")
        for axis in AXES:
            yield axis, b


class Lines:
    def __init__(self, b, r, theta, alpha, beta, tilt):
        self.b, self.r, self.tilt = b, r, tilt
        self.theta, self.alpha, self.beta = theta, alpha, beta

    def tent(self, t, center):
        k = (t-center) % self.b
        return max(0, self.r-min(k, self.b-k))

    def pulse(self, i, t):
        b = self.b
        return (self.alpha[i]*self.tent(t, b//3)
                + self.beta[i]*self.tent(t, 2*b//3))

    def line(self, i, t):
        """Integrated angle on a spoke from 0 to t, without the tilt."""
        m, k = divmod(t, self.b)
        r = self.r
        return (self.theta[i]*(2*r*m+min(k, r)+max(0, k-self.b+r))
                + self.pulse(i, k))

    def walk(self, moves):
        """Literal signed edges, including both spin and gauge seams."""
        b, n = self.b, 32*self.b
        x = [0]*4
        angle = 0
        for i, delta in moves:
            step = 1 if delta > 0 else -1
            for _ in range(abs(delta)):
                left = x[i] if step == 1 else x[i]-1
                add = self.tilt[i]
                if left % n == n-1:
                    add += M//2                 # adjoint rotation
                    angle += M//2               # antiperiodic spin
                if all(x[j] % b == 0 for j in AXES if j != i):
                    k = left % b
                    if k < self.r or k >= b-self.r:
                        add += self.theta[i]
                    add += self.pulse(i, left+1) - self.pulse(i, left)
                angle += step*add
                x[i] += step
        return angle % M

    def literal_q(self):
        steps = list(schedule(self.b))
        return Counter(self.walk((i, s*(x[i]//s % 3)) for i, s in steps)
                       for x in product(range(self.b), repeat=4))

    def counted_q(self):
        # A nonzero prefix has seen either one coordinate or a first turn.
        steps = list(schedule(self.b))
        digits = [Counter((k*s*self.tilt[i]) % M for k in range(3))
                  for i, s in steps]
        alive = [Counter() for _ in AXES]
        out = Counter()
        for k, (i, s) in enumerate(steps):
            turns = sum((alive[j] for j in AXES if i != j), Counter())
            out += multiply((turns, digits[k]-UNIT, *digits[k+1:]))
            # If still on axis i, all other prefixes are zero. Each
            # possible positive coordinate prefix is represented once.
            alive[i] = Counter((self.line(i, t)+t*self.tilt[i]) % M
                               for t in range(s, self.b, s))
        return out + sum(alive, UNIT)

    def literal_n(self):
        law = boxes(self.b)
        out = Counter()
        for z in product(law, repeat=4):
            weight = prod(law[t] for t in z)
            for order in ORDERS:
                out[self.walk((i, z[i]) for i in order)] += weight
        return out

    def counted_n(self):
        law = boxes(self.b)
        tilt, stay, leave = ([Counter() for _ in AXES] for _ in range(3))
        for i in AXES:
            for t, p in law.items():
                a = t*self.tilt[i]
                tilt[i][a % M] += p
                group = stay if t % self.b == 0 else leave
                group[i][(a+self.line(i, t)) % M] += p
        out = Counter()
        for order in ORDERS:
            for k, i in enumerate(order):
                out += multiply([stay[j] for j in order[:k]] + [leave[i]]
                                + [tilt[j] for j in order[k+1:]])
            out += multiply(stay)
        return out


def digits():
    turns = Counter()
    for t in product(range(3), repeat=4):
        hits = [i for i in AXES if t[i]]
        key = (hits[0], t[hits[0]]) if len(hits) > 1 else "other"
        turns[key] += 1
    require(turns == {(0, 1): 26, (0, 2): 26, (1, 1): 8, (1, 2): 8,
                      (2, 1): 2, (2, 2): 2, "other": 9}, turns)
    require(sum(x for (key, x) in turns.items()
                if key != "other" and key[0] < 2) == 68, "first two")
    for b in (3, 5, 7, 9, 27, 81, 243, 729, 2187, 6561):
        law = boxes(b)
        if b <= 9:
            require(Counter(map(sum, product(range(-(b//2), b//2+1), repeat=4)))
                    == law, ("four-box", b))
        require(sum(law.values()) == b**4, ("normalization", b))
        require(sum(x*x*m for x, m in law.items())*3 == (b*b-1)*b**4, ("variance", b))
        require(3*sum(m for x, m in law.items() if abs(x) >= b) < b**4, ("tail", b))
        require(3*law[0] == (2*b*b+1)*b, ("root", b))
        for t in range(b):
            require(sum(law.get(t+k*b, 0) for k in range(-2, 2)) == b**3, (b, t))
        if b >= 32:
            for x in range(-(b//4), b//4+1):
                require(law[x] >= (2*(b//32)+1)**3, ("interior", b, x))


def joint():
    # Check the cell Fourier formula on an interior pair with actual
    # backward windings. M divides the total phase resolution. The
    # charged coarse characters have frequencies 2*pi*k/32.
    lines = Lines(9, 1, (11, -4, 3, 9), (16, 3, 2, -2),
                  (-1, 2, 7, 3), (1, 5, -3, -1))
    law = boxes(lines.b)
    for d in ((1, 4, 5, 8), (2, 7, 4, 5)):
        ranges = [[(m, law[d[i]+lines.b*m]) for m in range(-2, 2)
                   if d[i]+lines.b*m in law] for i in AXES]
        for k in ((0, 0, 0, 0), (4, 60, 8, 84)):
            direct = Counter()
            for p in product(*ranges):
                m = [v[0] for v in p]
                weight = prod(v[1] for v in p)
                offset = sum(k[i]*m[i]-d[i]*lines.tilt[i] for i in AXES)
                for order in ORDERS:
                    a = lines.walk((i, d[i]+lines.b*m[i]) for i in order)
                    direct[(-a-offset) % M] += weight
            factored = Counter()
            for first in AXES:
                factors = []
                for i in AXES:
                    f = Counter()
                    for m, p in ranges[i]:
                        a = m*(k[i]+lines.b*lines.tilt[i])
                        if first == i:
                            a += (1+2*m)*lines.theta[i]*lines.r
                        f[-a % M] += p
                    factors.append(f)
                v = multiply(factors)
                for angle, weight in v.items():
                    factored[angle] += 6*weight
            require(factored == direct, ("cell Fourier", k, d))


def main():
    digits()
    joint()
    configs = [((1, 7, 11, -9), (7, -8, 13, 0), (2, -8, 0, -16), (0, 2, -4, 1)),
               ((-3, 1, 3, 4), (7, 9, 0, 1), (-7, -9, 0, -1), (-4, 1, 0, 0))]
    for k, args in enumerate(configs):
        for b in (3, 9, 27):
            if b == 27 and k:
                continue
            lines = Lines(b, max(1, b//9), *args)
            for axis in AXES:
                for t in range(-2*b, 2*b+1):
                    a = lines.line(axis, t)+t*lines.tilt[axis]
                    require(lines.walk([(axis, t)]) == a % M, (b, axis, t))
            q = lines.counted_q()
            require(sum(q.values()) == b**4, (b, "q total"))
            require(q == lines.literal_q(), (b, "cell paths"))
            n = lines.counted_n()
            require(sum(n.values()) == 24*b**16, (b, "n total"))
            if b == 3:
                require(n == lines.literal_n(), (b, "ordered paths"))
            if k:
                for j in range(M):
                    require(n[j] == n[-j % M], (b, "reflection", j))
    print(f"PASS {checks} exact checks on counts, prefixes, seams and all orders")


if __name__ == "__main__":
    main()
